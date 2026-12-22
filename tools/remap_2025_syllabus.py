#!/usr/bin/env python3
"""Unified 2025 IB Syllabus Remapper & Auditor using Gemini Decision 2 + Reasoning Tiebreaker.

For Group 4 sciences (physics, chemistry, biology):
  - Classifies every pre-2025 (2016 syllabus) SL & HL question into the canonical 2025 IB syllabus
    using multimodal Gemini Decision 2 (zero output tokens).
  - Determines:
      * subtopic_2025 (including T.1 Tools for Physics/Chem, or RETIRED for removed content)
      * secondary_subtopics (runner-up 2025 subtopics with calibrated prob >= 0.25)
      * in_2025_syllabus (calibrated boolean probability)
      * level_2025 (SL vs HL under the 2025 IB guide)
  - Escalates low-confidence (<0.70) or borderline/conflicting items to gemini-4-hydrogen
    with structured JSON output for high-precision tiebreaking.
  - Runs a second Decision 2 pass to assign a canonical 2025 archetype from tools/<subj>/archetypes.json.
  - Preserves original exam metadata (year, session, paper, source, legacyTopic, legacySubtopic,
    legacyArchetype, legacyLevel, syllabus="2016") non-destructively.

For Math AA (SL & HL):
  - Audits all 481 problems against the 2021+ IB Math AA syllabus (SL 1.1-5.11, AHL 1.10-5.19),
    escalates disagreements/low-confidence items to gemini-4-hydrogen, and verifies SL/HL level.

Usage:
  python tools/remap_2025_syllabus.py --subject physics [--apply]
  python tools/remap_2025_syllabus.py --subject chemistry [--apply]
  python tools/remap_2025_syllabus.py --subject biology [--apply]
  python tools/remap_2025_syllabus.py --subject math-aa [--apply]
"""
import argparse
import asyncio
import base64
import glob
import json
import os
import re
import sys
import time
import winreg
from collections import Counter
import httpx

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D2_ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/decisions"


def get_api_key():
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        k = winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment")
        key = winreg.QueryValueEx(k, "GEMINI_API_KEY")[0]
    return key


# ---------------------------------------------------------------------------
# Rich IB 2025 Syllabus Criteria (for Gemini Decision 2 + Tiebreaker)
# ---------------------------------------------------------------------------

PHYSICS_2025_CRITERIA = {
    "A.1": "A.1 Kinematics (SL): Displacement, velocity, acceleration, SUVAT equations, s-t/v-t/a-t graphs, projectile motion, fluid resistance/drag, vectors in kinematics.",
    "A.2": "A.2 Forces & Momentum (SL): Newton's laws, free-body diagrams, friction, Hooke's law, buoyancy/Stokes' law, linear momentum, impulse, collisions, circular motion & centripetal force.",
    "A.3": "A.3 Work, Energy & Power (SL): Work done, kinetic/gravitational/elastic potential energy, conservation of mechanical energy, power, efficiency & Sankey diagrams.",
    "A.4": "A.4 Rigid Body Mechanics (HL only): Torque, rotational kinematics, moment of inertia, rotational kinetic energy, angular momentum & angular impulse.",
    "A.5": "A.5 Galilean & Special Relativity (HL only): Reference frames, Galilean & Lorentz transformations, time dilation, length contraction, muon decay, spacetime diagrams, invariant interval. (NOT relativistic energy/momentum or General Relativity).",
    "B.1": "B.1 Thermal Energy Transfers (SL): Temperature, internal energy, specific heat capacity, latent heat, phase changes, conduction, convection, black-body radiation, Stefan-Boltzmann & Wien's laws.",
    "B.2": "B.2 Greenhouse Effect (SL): Solar constant, albedo, emissivity, Earth energy balance, greenhouse gases, molecular absorption, enhanced greenhouse effect.",
    "B.3": "B.3 Gas Laws (SL): Pressure, moles, ideal gas law PV=nRT, kinetic theory of gases, average KE, internal energy of monatomic ideal gas.",
    "B.4": "B.4 Thermodynamics (HL only): First law of thermodynamics, isobaric/isochoric/isothermal/adiabatic processes, P-V diagrams, heat engines, Carnot cycle, entropy & second law.",
    "B.5": "B.5 Current & Circuits (SL): Electric current, drift speed, potential difference, resistance, Ohm's law, resistivity, series/parallel circuits, potential dividers, EMF & internal resistance, electrical power. (NOT capacitors or diodes/rectification).",
    "C.1": "C.1 Simple Harmonic Motion (SL+HL): Oscillations, defining SHM equation a=-w^2 x, spring & pendulum periods (SL); sinusoidal displacement/velocity/energy equations & phase angle (HL).",
    "C.2": "C.2 Wave Model (SL): Transverse & longitudinal waves, wave equation v=f*lambda, displacement-distance & displacement-time graphs, electromagnetic spectrum. (NOT polarization/Malus's law).",
    "C.3": "C.3 Wave Phenomena (SL+HL): Reflection, refraction, Snell's law, total internal reflection, superposition, two-source/double-slit interference (SL); single-slit diffraction & diffraction gratings (HL). (NOT thin-film interference or Rayleigh resolution).",
    "C.4": "C.4 Standing Waves & Resonance (SL): Standing waves in strings and open/closed pipes, nodes/antinodes, harmonics, boundary conditions, damping & forced resonance.",
    "C.5": "C.5 Doppler Effect (SL+HL): Qualitative Doppler shift & light redshift z=v/c (SL); quantitative Doppler equations for moving source/observer (HL).",
    "D.1": "D.1 Gravitational Fields (SL+HL): Newton's law of gravitation, gravitational field strength, Kepler's laws, orbital speed (SL); gravitational potential, potential energy, escape speed, orbital energy, equipotentials (HL).",
    "D.2": "D.2 Electric & Magnetic Fields (SL+HL): Coulomb's law, electric field strength, uniform E-fields, magnetic field lines of currents/solenoids (SL); electric potential, electric potential energy, equipotentials, Millikan's experiment (HL).",
    "D.3": "D.3 Motion in Electromagnetic Fields (SL): Force on moving charge F=qvB sin(theta), circular motion in B-field, force on current-carrying wire F=BIL sin(theta), force between parallel wires, projectile motion in uniform E-field.",
    "D.4": "D.4 Induction (HL only): Magnetic flux, flux linkage, Faraday's law, Lenz's law, motional EMF, AC generators. (NOT transformers or diode rectification).",
    "E.1": "E.1 Structure of the Atom (SL+HL): Rutherford alpha scattering, discrete atomic energy levels, emission & absorption line spectra (SL); distance of closest approach, nuclear radius R=R0 A^(1/3), electron diffraction, Bohr angular momentum (HL).",
    "E.2": "E.2 Quantum Physics (HL only): Photoelectric effect, work function, stopping potential, photons, Compton scattering, de Broglie wavelength, wave-particle duality. (NOT Heisenberg uncertainty or wavefunction probability).",
    "E.3": "E.3 Radioactive Decay (SL+HL): Isotopes, alpha/beta/gamma decay, neutrinos, mass defect & binding energy, half-life (SL); decay constant, exponential decay N=N0 e^(-lambda t), activity, nuclear energy levels (HL). (NOT quarks/Feynman diagrams).",
    "E.4": "E.4 Fission (SL): Nuclear fission reactions, chain reactions, moderator, control rods, heat exchanger, fission energy calculations, nuclear waste.",
    "E.5": "E.5 Fusion & Stars (SL): Nuclear fusion, stellar parallax, luminosity & apparent brightness, HR diagram, main sequence, stellar evolution (white dwarfs, neutron stars, black holes). (NOT Hubble's law / cosmology / Big Bang / CMB).",
    "T.1": "T.1 Tools & Experimental Skills (SL): Generic SI units, orders of magnitude, random vs systematic errors, uncertainty propagation, error bars, or experimental graphing NOT primarily testing a specific Theme A-E physics topic.",
    "RETIRED": "RETIRED (Removed from 2025 IB Physics): Polarization & Malus's law, thin-film interference, Rayleigh resolution criterion, capacitors & RC circuits, transformers & diode rectification, quarks/leptons/Feynman diagrams (old 7.3), fossil/wind/hydro/solar power stations (old 8.1), Heisenberg uncertainty/tunneling, relativistic momentum/energy & General Relativity, fluid dynamics/Bernoulli (Opt B.3), lenses/mirrors/telescopes/fibre optics/medical imaging (Opt C), Hubble's law/Big Bang/cosmology (Opt D.3+).",
}

PHYSICS_HL_ONLY_SUBS = {"A.4", "A.5", "B.4", "D.4", "E.2"}
PHYSICS_2025_TOPIC_NUM = {
    "A.1": 14, "A.2": 14, "A.3": 14, "A.4": 14, "A.5": 14,
    "B.1": 15, "B.2": 15, "B.3": 15, "B.4": 15, "B.5": 15,
    "C.1": 16, "C.2": 16, "C.3": 16, "C.4": 16, "C.5": 16,
    "D.1": 17, "D.2": 17, "D.3": 17, "D.4": 17,
    "E.1": 18, "E.2": 18, "E.3": 18, "E.4": 18, "E.5": 18,
    "T.1": 19,
}

CHEMISTRY_2025_CRITERIA = {
    "S1.1": "S1.1 Particulate Nature of Matter (SL): Elements, compounds, mixtures, separation techniques (filtration, distillation, chromatography), kinetic molecular theory, changes of state, heating/cooling curves.",
    "S1.2": "S1.2 The Nuclear Atom (SL): Protons, neutrons, electrons, isotopes, nuclear notation, relative atomic mass, mass spectrometry for isotopic abundance.",
    "S1.3": "S1.3 Electron Configurations (SL+HL): Emission spectra, hydrogen line spectrum, electron configurations & orbitals (SL); successive ionization energies, convergence limit E=hf, first IE trends across periods (HL).",
    "S1.4": "S1.4 Counting Particles by Mass: The Mole (SL): Avogadro's constant, molar mass, empirical & molecular formulas, molarity/concentration, standard solutions.",
    "S1.5": "S1.5 Ideal Gases (SL): Ideal gas model, real vs ideal gases, molar volume of gases, ideal gas equation PV=nRT, combined gas law.",
    "S2.1": "S2.1 The Ionic Model (SL): Ionic bonding, formulas of ionic compounds, ionic lattice structure & physical properties (melting point, conductivity, brittleness).",
    "S2.2": "S2.2 The Covalent Model (SL+HL): Covalent bonds, coordinate bonds, Lewis formulas, VSEPR shapes & polarity (SL); intermolecular forces, covalent networks/allotropes (SL); expanded octets, formal charge, resonance, sigma/pi bonds, hybridization sp/sp2/sp3, ozone catalysis (HL).",
    "S2.3": "S2.3 The Metallic Model (SL+HL): Metallic bonding, electrical/thermal conductivity, malleability (SL); transition element metallic properties & high melting points (HL).",
    "S2.4": "S2.4 From Models to Materials (SL+HL): Bonding triangle (van Arkel-Ketelaar), alloys, addition polymers (SL) and condensation polymers (HL). (NOT liquid crystals, superconductors, nanotechnology, or X-ray diffraction).",
    "S3.1": "S3.1 The Periodic Table (SL+HL): Groups, periods, blocks, periodic trends in radius/IE/EA/EN, Period 3 oxides, Group 1 & 17 reactions (SL); transition metals, variable oxidation states, complex ions, ligands, d-orbital splitting & colour (HL).",
    "S3.2": "S3.2 Functional Groups & Organic Classification (SL+HL): Homologous series, functional groups, IUPAC naming, structural isomers, IHD, MS & IR spectroscopy (SL); stereoisomerism (cis-trans/E-Z & optical/enantiomers) & high-res 1H NMR splitting (HL). (NOT X-ray crystallography).",
    "R1.1": "R1.1 Measuring Enthalpy Changes (SL): Exothermic/endothermic reactions, enthalpy level diagrams, calorimetry q=mc*DeltaT, standard enthalpy of combustion/formation.",
    "R1.2": "R1.2 Energy Cycles in Reactions (SL+HL): Bond enthalpies, Hess's law, enthalpy cycles (SL); Born-Haber cycles, lattice enthalpy, enthalpy of solution & hydration (HL).",
    "R1.3": "R1.3 Energy from Fuels (SL): Combustion of fossil fuels & biofuels, incomplete combustion, carbon footprint, fuel cells (hydrogen/methanol), primary & secondary electrochemical batteries. (NOT nuclear fission/fusion or dye-sensitized solar cells).",
    "R1.4": "R1.4 Entropy & Spontaneity (HL only): Entropy changes Delta S, Gibbs free energy Delta G = Delta H - T*Delta S, spontaneity of reactions, Delta G = -RT ln K.",
    "R2.1": "R2.1 How Much? Amount of Chemical Change (SL): Balanced chemical equations, stoichiometric ratios, limiting reactant, theoretical & percentage yield, atom economy, titration & volumetric analysis.",
    "R2.2": "R2.2 How Fast? Rate of Chemical Change (SL+HL): Collision theory, rate graphs, Maxwell-Boltzmann distribution, catalysts (SL); rate expressions, orders of reaction, rate-determining step & mechanisms, Arrhenius equation (HL).",
    "R2.3": "R2.3 How Far? Extent of Chemical Change (SL+HL): Dynamic equilibrium, Le Chatelier's principle, equilibrium constant Kc & reaction quotient Q (SL); ICE table calculations & Delta G = -RT ln K (HL).",
    "R3.1": "R3.1 Proton Transfer Reactions (SL+HL): Bronsted-Lowry acids & bases, conjugate pairs, amphiprotic species, pH scale, Kw, strong vs weak acids/bases, acid reactions (SL); Ka/Kb/pKa/pKb calculations, pH curves, indicators, salt hydrolysis, buffer solutions (HL). (NOT acid deposition).",
    "R3.2": "R3.2 Electron Transfer Reactions (SL+HL): Oxidation states, balancing redox equations, activity series, organic oxidation/reduction (alcohols, aldehydes, ketones, carboxylic acids, nitrobenzene), voltaic cells, molten electrolysis (SL); standard electrode potentials E0, Delta G = -nFE, aqueous electrolysis & electroplating (HL). (NOT Winkler BOD method).",
    "R3.3": "R3.3 Electron Sharing Reactions (SL): Free-radical substitution of alkanes with halogens (homolytic fission, initiation, propagation, termination).",
    "R3.4": "R3.4 Electron-Pair Sharing Reactions (SL+HL): Lewis acids/bases, nucleophiles & electrophiles, nucleophilic substitution (SN1/SN2), electrophilic addition to alkenes (Markovnikov HL), electrophilic substitution of benzene (HL), organic synthesis routes.",
    "T.1": "T.1 Tools & Measurement Skills (SL): Generic uncertainties, significant figures, error propagation, or experimental graphical techniques NOT primarily testing a specific S1-R3 chemistry topic.",
    "RETIRED": "RETIRED (Removed from 2025 IB Chemistry): Acid deposition (old 8.5), Winkler method/BOD, X-ray crystallography (old 21.1), Option A Materials extras (liquid crystals, superconductors, nanotechnology, ICP-OES, chelation), Option B Biochemistry (proteins/lipids/carbs/vitamins/pigments/xenobiotics), Option C Nuclear/Solar/DSSC/Octane extras, Option D Medicinal Chemistry (aspirin, penicillin, opiates, taxol, antivirals, nuclear medicine).",
}

CHEMISTRY_HL_ONLY_SUBS = {"R1.4"}
CHEMISTRY_2025_TOPIC_NUM = {
    "S1.1": 23, "S1.2": 23, "S1.3": 23, "S1.4": 23, "S1.5": 23,
    "S2.1": 24, "S2.2": 24, "S2.3": 24, "S2.4": 24,
    "S3.1": 25, "S3.2": 25,
    "R1.1": 26, "R1.2": 26, "R1.3": 26, "R1.4": 26,
    "R2.1": 27, "R2.2": 27, "R2.3": 27,
    "R3.1": 28, "R3.2": 28, "R3.3": 28, "R3.4": 28,
    "T.1": 29,
}

BIOLOGY_2025_CRITERIA = {
    "A1.1": "A1.1 Water (SL): Water polarity, hydrogen bonding, cohesion, adhesion, thermal/solvent properties, buoyancy, water origin on Earth.",
    "A1.2": "A1.2 Nucleic Acids (SL+HL): DNA & RNA nucleotides, complementary base pairing, double helix (SL); Hershey-Chase, nucleosomes, directionality 5'-to-3' (HL).",
    "A2.1": "A2.1 Origins of Cells (HL only): Prebiotic Earth, Miller-Urey, spontaneous formation of carbon compounds, protocells, RNA world, LUCA, hydrothermal vents.",
    "A2.2": "A2.2 Cell Structure (SL+HL): Cell theory, microscopy & magnification, prokaryotic vs eukaryotic ultrastructure & micrographs, atypical cells (SL); origin of eukaryotic cells via endosymbiosis, cell differentiation & multicellularity (HL).",
    "A2.3": "A2.3 Viruses (HL only): Viral structural diversity, lytic & lysogenic cycles, rapid viral evolution (influenza/HIV), origins of viruses.",
    "A3.1": "A3.1 Diversity of Organisms (SL+HL): Biological species concept, binomial nomenclature, chromosome number, karyograms, genome size comparison, DNA barcoding.",
    "A3.2": "A3.2 Classification & Cladistics (HL only): Cladistics, cladograms, clades, molecular clocks, domains (Bacteria, Archaea, Eukarya), reclassification. (NOT memorizing plant/animal phyla).",
    "A4.1": "A4.1 Evolution & Speciation (SL+HL): Evidence for evolution (homologous structures, selective breeding, fossils), convergent evolution, speciation (allopatric/sympatric, polyploidy HL).",
    "A4.2": "A4.2 Conservation of Biodiversity (SL): Biodiversity crisis, anthropogenic extinctions, in situ & ex situ conservation, EDGE species.",
    "B1.1": "B1.1 Carbohydrates & Lipids (SL): Monosaccharides, disaccharides, polysaccharides (starch, glycogen, cellulose), triglycerides, fatty acids, phospholipids, steroids.",
    "B1.2": "B1.2 Proteins (SL+HL): Amino acids, peptide bonds, condensation/hydrolysis, denaturation (SL); primary/secondary/tertiary/quaternary structure, globular vs fibrous proteins (HL).",
    "B2.1": "B2.1 Membranes & Membrane Transport (SL+HL): Phospholipid bilayer, fluid mosaic model, diffusion, osmosis, facilitated diffusion, active transport, endocytosis/exocytosis (SL); membrane fluidity/cholesterol, gated channels, Na+/K+ pump, cell adhesion (HL).",
    "B2.2": "B2.2 Organelles & Compartmentalization (SL+HL): Membrane-bound organelles, compartmentalization advantages (lysosomes, nucleus, mitochondria, chloroplasts, ER, Golgi).",
    "B2.3": "B2.3 Cell Specialization (SL+HL): Stem cells, cell differentiation, surface area-to-volume ratio, specialized cell adaptations (alveolar pneumocytes, muscle, RBC, gametes).",
    "B3.1": "B3.1 Gas Exchange (SL+HL): Alveoli, ventilation mechanism, spirometry, gas exchange in leaves/stomata (SL); haemoglobin & fetal haemoglobin oxygen dissociation curves, Bohr shift (HL).",
    "B3.2": "B3.2 Transport (SL+HL): Mammalian circulatory system, heart structure, blood vessels, xylem transpiration & cohesion-tension (SL); cardiac cycle, tissue fluid, phloem translocation & pressure-flow (HL).",
    "B3.3": "B3.3 Muscle & Motility (HL only): Skeletal muscles, antagonistic pairs, sarcomere ultrastructure, sliding filament theory, joints, locomotion.",
    "B4.1": "B4.1 Adaptation to Environment (SL): Abiotic factors, range of tolerance, biomes (tropical rainforest, desert, etc.), adaptations of xerophytes/halophytes/extremophiles.",
    "B4.2": "B4.2 Ecological Niches (SL): Autotrophs, heterotrophs, saprotrophs, detritivores, holozoic/mixotrophic nutrition, fundamental vs realized niche, competitive exclusion.",
    "C1.1": "C1.1 Enzymes & Metabolism (SL+HL): Metabolism, anabolism/catabolism, enzyme catalysis, activation energy, temperature/pH/substrate effects (SL); competitive/non-competitive & end-product inhibition, intracellular vs extracellular enzymes (HL).",
    "C1.2": "C1.2 Cell Respiration (SL+HL): ATP, aerobic & anaerobic respiration, respirometry (SL); glycolysis, link reaction, Krebs cycle, oxidative phosphorylation & chemiosmosis (HL).",
    "C1.3": "C1.3 Photosynthesis (SL+HL): Photosynthetic pigments, chromatography, action/absorption spectra, limiting factors (SL); light-dependent reactions, photosystems, photophosphorylation, Calvin cycle (HL).",
    "C2.1": "C2.1 Chemical Signalling (HL only): Ligands, transmembrane vs intracellular receptors, secondary messengers (cAMP), epinephrine/insulin/steroid pathways, quorum sensing in bacteria.",
    "C2.2": "C2.2 Neural Signalling (SL+HL): Neurons, resting & action potentials, myelination, synaptic transmission, neurotransmitters (SL); oscilloscope traces, excitatory/inhibitory potentials, summation, pain/consciousness (HL).",
    "C3.1": "C3.1 Integration of Body Systems (SL+HL): Nervous & endocrine integration, reflex arcs, autonomic nervous system, heart/ventilation rate control, tropisms & auxin in plants (SL+HL).",
    "C3.2": "C3.2 Defence Against Disease (SL+HL): First-line skin/clotting, phagocytes, lymphocytes, antibodies, antibiotics & resistance, vaccination, herd immunity, zoonoses.",
    "C4.1": "C4.1 Populations & Communities (SL): Population sampling, quadrats, capture-mark-recapture (Lincoln index), carrying capacity, sigmoid growth, competition, predator-prey, mutualism, chi-squared test of association.",
    "C4.2": "C4.2 Transfers of Energy & Matter (SL): Food chains & webs, trophic levels, energy pyramids, 10% energy loss, carbon cycle, methanogenesis, peat, combustion, nutrient cycling.",
    "D1.1": "D1.1 DNA Replication (SL+HL): Semi-conservative DNA replication, helicase & DNA polymerase, PCR, gel electrophoresis & DNA profiling (SL); leading/lagging strands, Okazaki fragments, primase, ligase, DNA proofreading (HL).",
    "D1.2": "D1.2 Protein Synthesis (SL+HL): Transcription, genetic code, codons, translation at ribosomes (SL); directionality, promoter/non-coding DNA, mRNA splicing/introns, polysomes, protein destinations (HL).",
    "D1.3": "D1.3 Mutation & Gene Editing (SL+HL): Gene mutations (substitution, insertion, deletion), mutagens, sickle-cell anemia (SL); CRISPR-Cas9 gene editing, gene knockout, conserved sequences (HL).",
    "D2.1": "D2.1 Cell & Nuclear Division (SL+HL): Mitosis, cytokinesis, meiosis, crossing over, independent assortment, non-disjunction (SL); cell cycle phases, cyclins, cancer/tumors, mitotic index (HL).",
    "D2.2": "D2.2 Gene Expression (HL only): Regulation of transcription, transcription factors, epigenetics (DNA methylation, histone modification), phenotypic plasticity.",
    "D2.3": "D2.3 Water Potential (SL+HL): Water potential, osmosis in plant/animal tissues, plasmolysis, isotonic/hypotonic/hypertonic solutions (SL); solute potential & pressure potential equation (HL).",
    "D3.1": "D3.1 Reproduction (SL+HL): Sexual vs asexual reproduction, human reproductive systems, menstrual cycle hormones, IVF, pollination & seed germination (SL); gametogenesis (spermatogenesis/oogenesis), fertilization, implantation, placental hormones, phytochrome & flowering (HL).",
    "D3.2": "D3.2 Inheritance (SL+HL): Mendelian monohybrid crosses, Punnett grids, pedigrees, co-dominance, blood groups, sex linkage (SL); dihybrid crosses, gene linkage, recombinants, chi-squared test in genetics, polygenic inheritance (HL).",
    "D3.3": "D3.3 Homeostasis (SL+HL): Negative feedback, blood glucose regulation (insulin/glucagon, diabetes), thermoregulation (SL); osmoregulation, kidney/nephron ultrafiltration, Loop of Henle, ADH (HL).",
    "D4.1": "D4.1 Natural Selection (SL+HL): Variation, overproduction, differential survival, antibiotic resistance, sexual selection (SL); gene pools, allele frequencies, directional/stabilizing/disruptive selection, Hardy-Weinberg equilibrium (HL).",
    "D4.2": "D4.2 Stability & Change (SL): Ecosystem stability, tipping points, keystone species, eutrophication, bioaccumulation, ecological succession.",
    "D4.3": "D4.3 Climate Change (SL): Greenhouse effect, global warming, melting ice/albedo feedback, ocean acidification, phenology shifts, coral bleaching, carbon sequestration.",
    "RETIRED": "RETIRED (Removed from 2025 IB Biology): Human digestive system, stomach/villi absorption & digestive enzymes (old 6.1), memorizing plant & animal phyla (old 5.3 phyla tables), animal cloning/Dolly/GMOs not about CRISPR, Option A extras (eye/ear anatomy, brain regions, innate/learned ethology, psychoactive neuropharmacology), Option B Biotechnology (industrial fermenters, bioremediation, bioinformatics), Option D Human Physiology extras (essential nutrients/malnutrition, liver histology/functions, gastric acid).",
}

BIOLOGY_HL_ONLY_SUBS = {"A2.1", "A2.3", "A3.2", "B3.3", "C2.1", "D2.2"}
BIOLOGY_2025_TOPIC_NUM = {
    "A1.1": 13, "A1.2": 13, "A2.1": 13, "A2.2": 13, "A2.3": 13, "A3.1": 13, "A3.2": 13, "A4.1": 13, "A4.2": 13,
    "B1.1": 14, "B1.2": 14, "B2.1": 14, "B2.2": 14, "B2.3": 14, "B3.1": 14, "B3.2": 14, "B3.3": 14, "B4.1": 14, "B4.2": 14,
    "C1.1": 15, "C1.2": 15, "C1.3": 15, "C2.1": 15, "C2.2": 15, "C3.1": 15, "C3.2": 15, "C4.1": 15, "C4.2": 15,
    "D1.1": 16, "D1.2": 16, "D1.3": 16, "D2.1": 16, "D2.2": 16, "D2.3": 16, "D3.1": 16, "D3.2": 16, "D3.3": 16, "D4.1": 16, "D4.2": 16, "D4.3": 16,
}

# Unambiguous direct 1-to-1 legacy -> 2025 anchors (used ONLY to flag unexpected conflicts for tiebreaker review)
DIRECT_ANCHORS = {
    "physics": {
        "2.1": {"A.1"}, "2.2": {"A.2"}, "2.3": {"A.3"}, "2.4": {"A.2"},
        "3.1": {"B.1"}, "3.2": {"B.3"},
        "4.1": {"C.1"}, "4.2": {"C.2"}, "4.5": {"C.4"},
        "5.2": {"B.5"}, "5.3": {"B.5"}, "5.4": {"D.2", "D.3"},
        "6.1": {"A.2"}, "6.2": {"D.1"},
        "9.1": {"C.1"}, "9.2": {"C.3"}, "9.5": {"C.5"},
        "11.1": {"D.4"}, "12.2": {"E.1", "E.3"},
    },
    "chemistry": {
        "1.1": {"S1.1"}, "1.2": {"S1.4"},
        "2.1": {"S1.2"}, "2.2": {"S1.3"}, "12.1": {"S1.3"},
        "3.1": {"S3.1"}, "3.2": {"S3.1"}, "13.1": {"S3.1"}, "13.2": {"S3.1"},
        "4.1": {"S2.1"}, "4.2": {"S2.2"}, "4.3": {"S2.2"}, "4.4": {"S2.2"}, "4.5": {"S2.3"},
        "14.1": {"S2.2"}, "14.2": {"S2.2"},
        "5.1": {"R1.1"}, "5.2": {"R1.2"}, "5.3": {"R1.2"}, "15.1": {"R1.2"}, "15.2": {"R1.4"},
        "6.1": {"R2.2"}, "16.1": {"R2.2"}, "16.2": {"R2.2"},
        "7.1": {"R2.3"}, "17.1": {"R2.3"},
        "8.1": {"R3.1"}, "8.2": {"R3.1"}, "8.3": {"R3.1"}, "8.4": {"R3.1"}, "18.2": {"R3.1"}, "18.3": {"R3.1"},
        "9.2": {"R3.2"}, "19.1": {"R3.2"},
        "18.1": {"R3.4"}, "20.1": {"R3.4"}, "20.2": {"R3.4"}, "20.3": {"S3.2"},
    },
    "biology": {
        "1.3": {"B2.1"}, "1.4": {"B2.1", "D2.3"}, "1.5": {"A2.1", "B2.2"}, "1.6": {"D2.1"},
        "2.2": {"A1.1"}, "2.3": {"B1.1"}, "2.4": {"B1.2"}, "2.5": {"C1.1"},
        "2.6": {"A1.2"}, "2.8": {"C1.2"}, "2.9": {"C1.3"},
        "3.3": {"D2.1"}, "3.4": {"D3.2"},
        "4.2": {"C4.2"}, "4.3": {"C4.2"}, "4.4": {"D4.3"},
        "5.1": {"A4.1"}, "5.2": {"D4.1"}, "5.4": {"A3.2"},
        "6.2": {"B3.2"}, "6.3": {"C3.2"}, "6.4": {"B3.1"}, "6.5": {"C2.2"},
        "7.1": {"A1.2", "D1.1"}, "7.2": {"D1.2", "D2.2"}, "7.3": {"D1.2", "B1.2"},
        "8.1": {"C1.1"}, "8.2": {"C1.2"}, "8.3": {"C1.3"},
        "9.1": {"B3.2"}, "9.2": {"B3.2"}, "9.3": {"C3.1"}, "9.4": {"D3.1"},
        "10.1": {"D2.1"}, "10.2": {"D3.2"}, "10.3": {"D4.1", "A4.1"},
        "11.1": {"C3.2"}, "11.2": {"B3.3"}, "11.3": {"D3.3"}, "11.4": {"D3.1"},
    },
}

TOOLS_ARCHETYPE = {
    "physics": "Measurements, Uncertainties & Experimental Data Analysis",
    "chemistry": "Uncertainties, Measurement & Graphical Data Analysis",
}


def load_subjects():
    with open(os.path.join(ROOT, "data", "subjects.json"), encoding="utf-8") as f:
        return json.load(f)


def load_archetypes(subject_id):
    fp = os.path.join(ROOT, "tools", subject_id, "archetypes.json")
    if os.path.exists(fp):
        with open(fp, encoding="utf-8") as f:
            return json.load(f)
    return {}


def collect_compiled_files(subject_id):
    out = []
    if subject_id == "math-aa":
        for fp in sorted(glob.glob(os.path.join(ROOT, "compiled_batches", "*.json"))):
            out.append(fp)
    sub_dir = os.path.join(ROOT, "compiled_batches", subject_id)
    if os.path.isdir(sub_dir):
        for fp in sorted(glob.glob(os.path.join(sub_dir, "*.json"))):
            out.append(fp)
    return out


def b64_img(rel_path):
    fp = os.path.join(ROOT, rel_path)
    if not os.path.isfile(fp):
        return None
    with open(fp, "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")


def problem_summary_text(p):
    lines = [
        f"ID: {p['id']} | Original Exam: {p.get('year')} {p.get('session','')} {p.get('paper','')} {p.get('level','')} (original subtopic: {p.get('legacySubtopic') or p.get('subtopic')}, archetype: {p.get('legacyArchetype') or p.get('archetype')})",
        f"STATEMENT:\n{(p.get('statementLatex') or '')[:2200]}",
    ]
    if p.get("options"):
        opts = "\n".join(f"  {o.get('label','')}: {o.get('textLatex','')}" for o in p["options"])
        lines.append(f"OPTIONS:\n{opts[:1000]}")
    if p.get("parts"):
        parts = "\n".join(f"  {pt.get('label','')} [{pt.get('marks','')}m]: {pt.get('promptLatex','')}" for pt in p["parts"])
        lines.append(f"PARTS:\n{parts[:2000]}")
    if p.get("steps"):
        steps = "\n".join(f"  {st.get('part','')} {st.get('title','')}: {st.get('contentLatex','')}" for st in p["steps"][:8])
        lines.append(f"SOLUTION:\n{steps[:1800]}")
    if p.get("finalAnswerLatex"):
        lines.append(f"FINAL ANSWER: {p['finalAnswerLatex'][:400]}")
    return "\n\n".join(lines)


async def call_d2(client, sem, api_key, payload, retries=8):
    async with sem:
        r = None
        for attempt in range(retries):
            try:
                r = await client.post(
                    D2_ENDPOINT,
                    json=payload,
                    headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
                    timeout=60.0,
                )
                if r.status_code == 200:
                    return r.json()
                if r.status_code in (429, 500, 502, 503, 504):
                    await asyncio.sleep(min(30.0, 1.5 * (1.7 ** attempt)))
                    continue
                raise RuntimeError(f"D2 HTTP {r.status_code}: {r.text[:300]}")
            except (httpx.TimeoutException, httpx.ConnectError, httpx.ReadError):
                await asyncio.sleep(min(20.0, 1.5 * (1.7 ** attempt)))
        raise RuntimeError(f"D2 max retries exceeded (status={r.status_code if r is not None else 'net'})")


async def call_reasoning(client, sem, api_key, prompt_text, img_b64=None, retries=6):
    parts = [{"text": prompt_text}]
    if img_b64:
        parts.append({"inline_data": {"mime_type": "image/png", "data": img_b64}})
    payload = {
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {
            "temperature": 0.1,
            "responseMimeType": "application/json",
        },
    }
    async with sem:
        r = None
        for attempt in range(retries):
            try:
                r = await client.post(
                    GEN_ENDPOINT,
                    json=payload,
                    headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
                    timeout=90.0,
                )
                if r.status_code == 200:
                    data = r.json()
                    text = data["candidates"][0]["content"]["parts"][0]["text"]
                    return json.loads(text)
                if r.status_code in (429, 500, 502, 503, 504):
                    await asyncio.sleep(min(30.0, 2.0 * (1.8 ** attempt)))
                    continue
                raise RuntimeError(f"Reasoning HTTP {r.status_code}: {r.text[:300]}")
            except (httpx.TimeoutException, httpx.ConnectError, httpx.ReadError, KeyError, json.JSONDecodeError):
                await asyncio.sleep(min(20.0, 2.0 * (1.8 ** attempt)))
        raise RuntimeError(f"Reasoning max retries exceeded (status={r.status_code if r is not None else 'net'})")


def get_subject_config(subject_id):
    if subject_id == "physics":
        return {
            "label": "IB Physics",
            "criteria": PHYSICS_2025_CRITERIA,
            "hl_only": PHYSICS_HL_ONLY_SUBS,
            "topic_num": PHYSICS_2025_TOPIC_NUM,
            "anchors": DIRECT_ANCHORS["physics"],
        }
    if subject_id == "chemistry":
        return {
            "label": "IB Chemistry",
            "criteria": CHEMISTRY_2025_CRITERIA,
            "hl_only": CHEMISTRY_HL_ONLY_SUBS,
            "topic_num": CHEMISTRY_2025_TOPIC_NUM,
            "anchors": DIRECT_ANCHORS["chemistry"],
        }
    if subject_id == "biology":
        return {
            "label": "IB Biology",
            "criteria": BIOLOGY_2025_CRITERIA,
            "hl_only": BIOLOGY_HL_ONLY_SUBS,
            "topic_num": BIOLOGY_2025_TOPIC_NUM,
            "anchors": DIRECT_ANCHORS["biology"],
        }
    if subject_id in ("math-aa", "economics"):
        subjects = load_subjects()
        subj = next(s for s in subjects if s["id"] == subject_id)
        criteria = {}
        hl_only = set()
        topic_num = {}
        for t in subj["topics"]:
            for s in t["subtopics"]:
                criteria[s["code"]] = f"{t['name']}: {s['code']} {s['name']} ({s['level']})"
                topic_num[s["code"]] = int(t["topic"])
                if s["level"] == "HL":
                    hl_only.add(s["code"])
        return {
            "label": f"IB {subj['name']}",
            "criteria": criteria,
            "hl_only": hl_only,
            "topic_num": topic_num,
            "anchors": {},
        }
    raise ValueError(f"Unsupported subject: {subject_id}")


async def classify_science_item(client, sem, api_key, p, cfg):
    txt = problem_summary_text(p)
    inp = [{"type": "text", "text": txt}]
    imgs = p.get("diagramImages") or []
    if imgs:
        b = b64_img(imgs[0])
        if b:
            inp.append({"type": "image", "data": b, "mime_type": "image/png"})

    questions = {
        "subtopic_2025": {
            "type": "choice",
            "instructions": (
                f"Classify this pre-2025 {cfg['label']} question into the single best primary 2025 syllabus subtopic. "
                "Choose RETIRED if the main concept or required equation was removed from the 2025 IB syllabus."
            ),
            "criteria": cfg["criteria"],
        },
        "in_2025_syllabus": {
            "type": "noul",
            "instructions": (
                f"Is the physics/science knowledge required to solve this question still assessed on the 2025 {cfg['label']} syllabus (SL or HL)? "
                "Answer NO if solving the question relies on concepts, formulas, or retired Option content removed from the 2025 syllabus."
            ),
        },
        "level_2025": {
            "type": "choice",
            "instructions": (
                f"Under the 2025 {cfg['label']} syllabus (ignoring whether the original 2016 paper was SL or HL), "
                "does this question test SL (Standard Level core) content, or does it require HL (Higher Level only) content?"
            ),
            "criteria": {
                "SL": "All concepts and equations needed to answer this question are within the 2025 Standard Level (SL) syllabus.",
                "HL": "At least one concept, equation, or sub-part requires 2025 Higher Level (HL only) syllabus content.",
            },
        },
    }
    resp = await call_d2(client, sem, api_key, {"model": "gemini-decision-2", "input": inp, "questions": questions})
    ans = resp["answers"]
    sub = ans["subtopic_2025"]["choice"]
    sub_conf = round(ans["subtopic_2025"]["confidence"], 4)
    probs = ans["subtopic_2025"]["probabilities"]
    top3 = sorted(
        [(k, round(v, 4)) for k, v in probs.items()],
        key=lambda x: -x[1],
    )[:4]
    secondary = [k for k, v in top3[1:] if v >= 0.22 and k not in ("RETIRED", "T.1") and k != sub]
    in_2025_prob = round(ans["in_2025_syllabus"]["noul"], 4)
    lvl_2025 = ans["level_2025"]["choice"]
    lvl_conf = round(ans["level_2025"]["confidence"], 4)
    return {
        "id": p["id"],
        "origSubtopic": p.get("legacySubtopic") or p.get("subtopic"),
        "origLevel": p.get("legacyLevel") or p.get("level"),
        "subtopic2025": sub,
        "subtopicConf": sub_conf,
        "top3": top3,
        "secondarySubtopics": secondary,
        "in2025Prob": in_2025_prob,
        "level2025": lvl_2025,
        "level2025Conf": lvl_conf,
        "tokens": resp.get("usage", {}).get("total_input_tokens", 0),
    }


async def classify_audit_item(client, sem, api_key, p, cfg, subject_id):
    txt = problem_summary_text(p)
    inp = [{"type": "text", "text": txt}]
    imgs = p.get("diagramImages") or []
    if imgs:
        b = b64_img(imgs[0])
        if b:
            inp.append({"type": "image", "data": b, "mime_type": "image/png"})

    syl_year = "2022" if subject_id == "economics" else "2021"
    questions = {
        "subtopic": {
            "type": "choice",
            "instructions": (
                f"Classify this {cfg['label']} question into the single best primary {syl_year}+ syllabus subtopic."
            ),
            "criteria": cfg["criteria"],
        },
        "in_syllabus": {
            "type": "noul",
            "instructions": f"Is all knowledge needed to solve this question still assessed in the current ({syl_year}+) {cfg['label']} syllabus (SL or HL)?",
        },
        "level": {
            "type": "choice",
            "instructions": f"Under the current ({syl_year}+) {cfg['label']} syllabus, is this question solvable with SL knowledge alone, or does it require HL-only content?",
            "criteria": {
                "SL": f"Solvable entirely within {cfg['label']} SL.",
                "HL": f"Requires {cfg['label']} HL-only content (HL subtopics or Paper 3 HL depth).",
            },
        },
    }
    resp = await call_d2(client, sem, api_key, {"model": "gemini-decision-2", "input": inp, "questions": questions})
    ans = resp["answers"]
    sub = ans["subtopic"]["choice"]
    top3 = sorted([(k, round(v, 4)) for k, v in ans["subtopic"]["probabilities"].items()], key=lambda x: -x[1])[:4]
    return {
        "id": p["id"],
        "origSubtopic": p.get("legacySubtopic") or p.get("subtopic"),
        "origLevel": p.get("legacyLevel") or p.get("level"),
        "subtopic2025": sub,
        "subtopicConf": round(ans["subtopic"]["confidence"], 4),
        "top3": top3,
        "secondarySubtopics": [k for k, v in top3[1:] if v >= 0.25 and k != sub],
        "in2025Prob": round(ans["in_syllabus"]["noul"], 4),
        "level2025": ans["level"]["choice"],
        "level2025Conf": round(ans["level"]["confidence"], 4),
        "tokens": resp.get("usage", {}).get("total_input_tokens", 0),
    }


def needs_tiebreaker(subject_id, r, cfg):
    if subject_id in ("math-aa", "economics"):
        # Escalate only if Decision 2 strongly disagrees with existing tag OR says out of syllabus
        if r["in2025Prob"] < 0.50:
            return "out_of_syllabus"
        if r["subtopic2025"] != r["origSubtopic"] and r["subtopicConf"] >= 0.55:
            return "subtopic_mismatch"
        if r["level2025"] != r["origLevel"] and r["level2025Conf"] >= 0.75:
            return "level_mismatch"
        return None

    sub = r["subtopic2025"]
    conf = r["subtopicConf"]
    in_p = r["in2025Prob"]
    orig = r["origSubtopic"]

    if conf < 0.68:
        return "low_sub_conf"
    if 0.35 <= in_p <= 0.65:
        return "borderline_in2025"
    if sub == "RETIRED" and in_p >= 0.65:
        return "retired_conflict"
    if sub != "RETIRED" and in_p < 0.35:
        return "active_but_low_in2025"
    anchors = cfg["anchors"].get(orig)
    if anchors and sub not in anchors and sub != "T.1":
        return "anchor_conflict"
    return None


async def run_tiebreaker(client, sem, api_key, p, r, cfg, reason, subject_id):
    valid_codes = list(cfg["criteria"].keys())
    crit_lines = "\n".join(f"- {k}: {v}" for k, v in cfg["criteria"].items())
    txt = problem_summary_text(p)
    img_b64 = None
    if p.get("diagramImages"):
        img_b64 = b64_img(p["diagramImages"][0])

    if subject_id in ("math-aa", "economics"):
        syl_year = "2022" if subject_id == "economics" else "2021"
        prompt = (
            f"You are an expert {cfg['label']} examiner ({syl_year}+ syllabus).\n"
            f"Verify the exact primary subtopic, syllabus fit, and SL/HL level of this question.\n"
            f"Flag reason: {reason}\n"
            f"Current tag: {r['origSubtopic']} ({r['origLevel']}) | Decision-2 suggestion: {r['subtopic2025']} (conf={r['subtopicConf']}, top={r['top3']}), inSyllabus={r['in2025Prob']}, level={r['level2025']}\n\n"
            f"VALID SUBTOPICS:\n{crit_lines}\n\n"
            f"QUESTION:\n{txt}\n\n"
            f"Return JSON with exact keys:\n"
            f'{{"subtopic": "<exact code from list>", "secondarySubtopics": ["<optional 0-2 codes>"], "inSyllabus": true/false, "level": "SL" or "HL", "note": "<brief 1-sentence justification>"}}'
        )
    else:
        prompt = (
            f"You are an expert {cfg['label']} examiner specializing in the 2025 IB syllabus (first assessment May 2025).\n"
            f"Remap this pre-2025 (2016 syllabus) question accurately onto the 2025 syllabus.\n"
            f"Flag reason: {reason}\n"
            f"Original 2016 tag: {r['origSubtopic']} ({r['origLevel']})\n"
            f"Decision-2 candidates: {r['top3']} | in2025Prob={r['in2025Prob']} | level2025={r['level2025']}\n\n"
            f"VALID 2025 CODES:\n{crit_lines}\n\n"
            f"QUESTION:\n{txt}\n\n"
            f"Rules:\n"
            f"- Choose RETIRED only if solving the question genuinely requires content removed from the 2025 IB syllabus.\n"
            f"- If a question has multiple parts where the main body is in the 2025 syllabus and only a minor part is slightly off, classify it under the primary 2025 subtopic with fit='partial'.\n"
            f"- If the primary subtopic is HL-only in 2025 ({sorted(cfg['hl_only'])}), level MUST be 'HL'.\n"
            f"- Return strict JSON:\n"
            f'{{"subtopic": "<exact code from list>", "secondarySubtopics": ["<0-2 valid non-RETIRED codes>"], "fit": "direct"|"partial"|"tools"|"retired", "level": "SL"|"HL", "note": "<brief 1-sentence justification>"}}'
        )

    res = await call_reasoning(client, sem, api_key, prompt, img_b64=img_b64)
    sub = res.get("subtopic")
    if sub not in valid_codes:
        sub = r["subtopic2025"]
    lvl = str(res.get("level", r["level2025"])).upper()
    if lvl not in ("SL", "HL"):
        lvl = r["level2025"]
    if sub in cfg["hl_only"]:
        lvl = "HL"
    sec = [s for s in (res.get("secondarySubtopics") or []) if s in valid_codes and s not in (sub, "RETIRED", "T.1")][:2]
    fit = res.get("fit")
    if subject_id in ("math-aa", "economics"):
        fit = "direct" if res.get("inSyllabus", True) else "retired"
    else:
        if sub == "RETIRED":
            fit = "retired"
        elif sub == "T.1":
            fit = "tools"
        elif fit not in ("direct", "partial"):
            fit = "direct"
    return {
        "subtopic2025": sub,
        "secondarySubtopics": sec,
        "level2025": lvl,
        "fit": fit,
        "note": res.get("note", ""),
        "reason": reason,
    }


async def pick_archetype_d2(client, sem, api_key, p, sub25, archs):
    if sub25 == "RETIRED":
        return p.get("legacyArchetype") or p.get("archetype") or "Retired Pre-2025 Topic", 1.0, 0
    if sub25 == "T.1":
        return TOOLS_ARCHETYPE.get(p.get("subject", "physics"), "Experimental Skills & Uncertainties"), 1.0, 0
    options = archs.get(sub25) or []
    if not options:
        return p.get("archetype") or sub25, 1.0, 0
    if len(options) == 1:
        return options[0], 1.0, 0

    txt = problem_summary_text(p)
    payload = {
        "model": "gemini-decision-2",
        "input": [{"type": "text", "text": txt}],
        "questions": {
            "archetype": {
                "type": "choice",
                "instructions": f"Pick the single best canonical 2025 archetype inside subtopic {sub25}.",
                "criteria": {a: a for a in options},
            }
        },
    }
    resp = await call_d2(client, sem, api_key, payload)
    ans = resp["answers"]["archetype"]
    return ans["choice"], round(ans["confidence"], 4), resp.get("usage", {}).get("total_input_tokens", 0)


def resolve_final_decision(subject_id, p, rec, cfg):
    tb = rec.get("tiebreaker")
    if tb:
        sub = tb["subtopic2025"]
        lvl = tb["level2025"]
        fit = tb["fit"]
        sec = tb["secondarySubtopics"]
        conf = 0.95
    else:
        sub = rec["subtopic2025"]
        lvl = rec["level2025"]
        sec = rec.get("secondarySubtopics") or []
        conf = rec["subtopicConf"]
        if sub == "RETIRED" or rec["in2025Prob"] < 0.35:
            sub = "RETIRED"
            fit = "retired"
            sec = []
        elif sub == "T.1":
            fit = "tools"
        else:
            fit = "direct"

    if sub in cfg["hl_only"]:
        lvl = "HL"
    # Preserve original Paper 3 HL level on Math AA & Economics
    if subject_id in ("math-aa", "economics") and p.get("paper") == "P3":
        lvl = "HL"
    return sub, sec, lvl, fit, conf


def apply_to_batches(subject_id, cache, cfg):
    files = collect_compiled_files(subject_id)
    updated_count = 0
    retired_count = 0
    changed_audit = 0

    for fp in files:
        with open(fp, encoding="utf-8") as f:
            arr = json.load(f)
        dirty = False
        for p in arr:
            pid = p["id"]
            if subject_id in ("math-aa", "economics"):
                # Tag syllabus era cleanly
                yr = int(p.get("year") or 0)
                cutoff = 2022 if subject_id == "economics" else 2021
                old_lbl = "2013" if subject_id == "economics" else "pre-2021"
                new_lbl = "2022" if subject_id == "economics" else "2021"
                if not p.get("syllabus"):
                    p["syllabus"] = old_lbl if (yr and yr < cutoff) else new_lbl
                    dirty = True
                rec = cache.get(pid)
                if rec and rec.get("tiebreaker"):
                    tb = rec["tiebreaker"]
                    new_sub = tb["subtopic2025"]
                    new_lvl = tb["level2025"]
                    if p.get("paper") == "P3":
                        new_lvl = "HL"
                    if tb["fit"] == "retired":
                        p["syllabus2025Fit"] = "retired"
                        p["remapNote"] = tb.get("note", "")
                        retired_count += 1
                        dirty = True
                    elif new_sub != p.get("subtopic") or new_lvl != p.get("level"):
                        p.setdefault("legacySubtopic", p.get("subtopic"))
                        p.setdefault("legacyTopic", p.get("topic"))
                        p.setdefault("legacyLevel", p.get("level"))
                        p["subtopic"] = new_sub
                        p["topic"] = cfg["topic_num"][new_sub]
                        p["level"] = new_lvl
                        if tb["secondarySubtopics"]:
                            p["secondarySubtopics"] = tb["secondarySubtopics"]
                        p["remapNote"] = tb.get("note", "")
                        changed_audit += 1
                        dirty = True
                continue

            # Group 4 sciences
            syl = str(p.get("syllabus") or "")
            if syl == "2025":
                if p.get("syllabus2025Fit") != "native":
                    p["syllabus2025Fit"] = "native"
                    dirty = True
                continue

            if syl != "2016":
                continue
            rec = cache.get(pid)
            if not rec:
                continue

            # Preserve original 2016 metadata once (idempotent!)
            if "legacySubtopic" not in p:
                p["legacyTopic"] = p.get("topic")
                p["legacySubtopic"] = p.get("subtopic")
                p["legacyArchetype"] = p.get("archetype")
                p["legacyLevel"] = p.get("level")

            sub, sec, lvl, fit, conf = resolve_final_decision(subject_id, p, rec, cfg)
            p["syllabus2025Fit"] = fit
            p["remapConfidence"] = conf
            if sec:
                p["secondarySubtopics"] = sec
            else:
                p.pop("secondarySubtopics", None)

            if fit == "retired":
                # Keep original legacy topic/subtopic/level intact on retired items, mark clearly
                p["topic"] = p["legacyTopic"]
                p["subtopic"] = p["legacySubtopic"]
                p["archetype"] = p["legacyArchetype"]
                p["level"] = p["legacyLevel"]
                retired_count += 1
            else:
                p["topic"] = cfg["topic_num"][sub]
                p["subtopic"] = sub
                p["level"] = lvl
                if rec.get("archetype2025"):
                    p["archetype"] = rec["archetype2025"]
                updated_count += 1
            dirty = True

        if dirty:
            with open(fp, "w", encoding="utf-8") as f:
                json.dump(arr, f, ensure_ascii=False, indent=2)
                f.write("\n")

    if subject_id in ("math-aa", "economics"):
        print(f"[APPLY {subject_id}] Verified all batches; updated {changed_audit} reclassified items, {retired_count} retired + syllabus era tags.")
    else:
        print(f"[APPLY {subject_id}] Remapped {updated_count} pre-2025 items to 2025 structure | {retired_count} marked retired.")


async def run_subject(subject_id, do_apply=False, concurrency=25):
    api_key = get_api_key()
    cfg = get_subject_config(subject_id)
    archs = load_archetypes(subject_id)

    cache_dir = os.path.join(ROOT, "raw_batches", subject_id)
    os.makedirs(cache_dir, exist_ok=True)
    cache_path = os.path.join(cache_dir, "_remap_2025.json")
    cache = json.load(open(cache_path, encoding="utf-8")) if os.path.exists(cache_path) else {}

    files = collect_compiled_files(subject_id)
    targets = []
    for fp in files:
        arr = json.load(open(fp, encoding="utf-8"))
        for p in arr:
            if subject_id in ("math-aa", "economics"):
                targets.append(p)
            elif str(p.get("syllabus") or "") == "2016":
                targets.append(p)

    by_id = {p["id"]: p for p in targets}
    print(f"=== {subject_id.upper()}: {len(targets)} target problems ({len(cache)} cached) ===")
    t0 = time.time()
    d2_sem = asyncio.Semaphore(concurrency)
    pro_sem = asyncio.Semaphore(10)

    async with httpx.AsyncClient() as client:
        # PASS 1: Gemini Decision 2
        todo_p1 = [p for p in targets if p["id"] not in cache]
        if todo_p1:
            print(f"Pass 1 (Gemini Decision 2): {len(todo_p1)} items...")
            for i in range(0, len(todo_p1), 100):
                chunk = todo_p1[i : i + 100]
                if subject_id in ("math-aa", "economics"):
                    res = await asyncio.gather(*(classify_audit_item(client, d2_sem, api_key, p, cfg, subject_id) for p in chunk))
                else:
                    res = await asyncio.gather(*(classify_science_item(client, d2_sem, api_key, p, cfg) for p in chunk))
                for r in res:
                    cache[r["id"]] = r
                with open(cache_path, "w", encoding="utf-8") as f:
                    json.dump(cache, f, ensure_ascii=False, indent=1)
                print(f"  P1 {min(i+100, len(todo_p1))}/{len(todo_p1)} ({time.time()-t0:.1f}s)")

        # PASS 2: Export any flagged/uncertain items for Antigravity subagent review
        # (NEVER call paid generative Gemini models over the API — use Antigravity subagents instead!)
        flagged_export = []
        reason_counts = Counter()
        for pid, r in cache.items():
            if pid not in by_id:
                continue
            reason = needs_tiebreaker(subject_id, r, cfg)
            if reason:
                reason_counts[reason] += 1
                if "tiebreaker" not in r:
                    flagged_export.append({"id": pid, "reason": reason, "d2": r})
        if flagged_export:
            flagged_path = os.path.join(cache_dir, "_flagged_for_antigravity.json")
            with open(flagged_path, "w", encoding="utf-8") as f:
                json.dump(flagged_export, f, ensure_ascii=False, indent=2)
            print(f"Pass 2: Exported {len(flagged_export)} flagged items to {flagged_path} for Antigravity subagent review ({dict(reason_counts)})")
        else:
            print(f"Pass 2: All {sum(reason_counts.values())} flagged items already resolved in cache ({dict(reason_counts)})")

        # PASS 3: Canonical 2025 archetype selection (for sciences)
        if subject_id not in ("math-aa", "economics"):
            todo_p3 = []
            for pid, r in cache.items():
                if pid not in by_id or "archetype2025" in r:
                    continue
                sub, _, _, fit, _ = resolve_final_decision(subject_id, by_id[pid], r, cfg)
                todo_p3.append((by_id[pid], sub))
            print(f"Pass 3 (Decision 2 canonical 2025 archetypes): {len(todo_p3)} to run")
            if todo_p3:
                for i in range(0, len(todo_p3), 100):
                    chunk = todo_p3[i : i + 100]
                    res = await asyncio.gather(*(pick_archetype_d2(client, d2_sem, api_key, p, sub, archs) for p, sub in chunk))
                    for (p, _), (arch, aconf, toks) in zip(chunk, res):
                        cache[p["id"]]["archetype2025"] = arch
                        cache[p["id"]]["archetype2025Conf"] = aconf
                        cache[p["id"]]["archTokens"] = toks
                    with open(cache_path, "w", encoding="utf-8") as f:
                        json.dump(cache, f, ensure_ascii=False, indent=1)
                    print(f"  P3 {min(i+100, len(todo_p3))}/{len(todo_p3)} ({time.time()-t0:.1f}s)")

    # Print diagnostic summary
    fits = Counter()
    subs = Counter()
    lvls = Counter()
    lvl_changes = 0
    total_tokens = 0
    for pid, p in by_id.items():
        r = cache[pid]
        sub, sec, lvl, fit, conf = resolve_final_decision(subject_id, p, r, cfg)
        fits[fit] += 1
        subs[sub] += 1
        lvls[lvl] += 1
        if lvl != r["origLevel"] and fit != "retired":
            lvl_changes += 1
        total_tokens += r.get("tokens", 0) + r.get("archTokens", 0)

    print(f"\n=== SUMMARY {subject_id.upper()} ({time.time()-t0:.1f}s) ===")
    print(f"  Fits: {dict(fits)}")
    print(f"  2025 Levels: {dict(lvls)} (level shifts vs original exam: {lvl_changes})")
    print(f"  Decision-2 tokens: {total_tokens:,} (~${total_tokens * 0.10 / 1e6:.3f})")
    print(f"  Subtopic distribution: {dict(sorted(subs.items()))}")

    if do_apply:
        apply_to_batches(subject_id, cache, cfg)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--subject", required=True, choices=["physics", "chemistry", "biology", "math-aa", "economics"])
    parser.add_argument("--apply", action="store_true", help="Write remapped fields back into compiled_batches/")
    parser.add_argument("--concurrency", type=int, default=25)
    args = parser.parse_args()
    asyncio.run(run_subject(args.subject, do_apply=args.apply, concurrency=args.concurrency))


if __name__ == "__main__":
    main()
