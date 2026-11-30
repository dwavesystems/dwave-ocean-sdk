.. _qpu_analog_digital_quantum_computation:

===========================================
What Is Analog-Digital Quantum Computation?
===========================================

Analog-digital quantum computing (ADQC) is used to study how a prepared
quantum state evolves and tries to answer the question: *How does a quantum
system evolve from a specified initial state?* That is, a quantum system is
programmed to start in an excited state and evolve, exhibiting quantum dynamics
such as oscillation, propagation, interference, and  localization. Being able to
perform such quantum simulations---which are inherently analog---is close to
Feynman's vision of simulating matter at the quantum level [Fey1982]_. To
simulate such quantum evolution and the dynamics of quantum systems,
|dwave_short|'s implementation of ADQC\ [#]_ combines programmable analog
evolution with gate-based initialization and readout. The three steps of such an
implementation are shown in :numref:`Figure %s <adqcPrepEvoMeas>`.

.. figure:: ../_images/adqc_prep_evolve_measure.png
    :name: adqcPrepEvoMeas
    :align: center
    :alt: Three steps of |dwave_short| ADQC: the left side is
        digital preparation; the middle is analog evolution; and the right side
        is digital detection.

    Three steps of |dwave_short| ADQC: 1) Digital Preparation: Initialize the
    quantum system in a desired state; 2) Analog Evolution: Evolve the system
    under a programmed Hamiltonian; 3) Digital Detection: Measure the system in
    an arbitrary basis. The illustrated XY Hamiltonian is an effective
    description in the weak-coupling regime [Des2026]_.

These three steps are implemented via the
:ref:`multicolor-annealing feature <qpu_experimental_research_multicolor_annealing>`,
wherein qubits initialize a quantum state, the programmed analog state evolves,
and the resulting state is measured. Measurements along different axes---different
views of the quantum state---provide complementary information about the
simulated system. During analog evolution, interactions among the qubits
generate the simulated dynamics directly, without approximating the evolution
through a sequence of gates [Des2026]_. The evolution is governed by a
programmable :ref:`Hamiltonian <qpu_quantum_annealing_intro_hamiltonian>`---the
mathematical description of the simulated system's energies and interactions.
You control the simulated quantum evolution by programming the Hamiltonian's
terms. Repeating the experiment for different evolution intervals provides
snapshots of the simulated quantum evolution.

.. [#] Because other types of ADQC have also been demonstrated in trapped-ion,
    superconducting-circuit, and neutral-atom systems, herein, the term *AQDC*
    refers to |dwave_short|'s specific implementation of AQDC, unless the term
    |dwave_short| ADQC is required for clarity.

What Can You Do with ADQC?
==========================

Simulating the dynamics of quantum system, which are inherently analog, is one
of the most promising applications of today's quantum computers; and, notably,
D-Wave ADQC's effective coherence time compares favorably to competing quantum
computers [Dwave9]_. Furthermore, |dwave_short| ADQC has been demonstrated on
various applications such as the following:

*   **How quantum states change over time.** Observe single-qubit oscillations
    and the exchange of an excitation between interacting qubits---phenomena
    known as Larmor precession and spin exchange.

*   **How excitations move and interfere.** Track an excitation as it moves
    through a programmed network. In a ring, each site is connected to its two
    neighbors, so an excitation can propagate in both directions and interfere
    as the contributions meet. The periodic-chain experiments in [Des2026]_
    demonstrate this propagation and interference.

    :numref:`Figure %s <adqcQuantumWalkRing>` presents the dynamics in two
    views. On the left, the horizontal axis is detector delay in nanoseconds;
    the vertical axis is displacement around the ring relative to the initial
    excitation. Each column shows magnetization at a selected delay, assembled
    from measurements at the end of repeated runs. Blue and red indicate
    positive and negative magnetization, respectively, and pale regions
    indicate values near 0. These signed values describe the measured spin
    component, not the probability of finding an excitation.

    The outward-sloping bands show the signal spreading around the ring. The
    subsequent pattern reflects oscillation and interference as the signal
    travels around the closed chain. On the right, the sites are arranged in a
    circle and colored by their magnetization at one selected delay. This
    view connects the time-dependent pattern to the ring's geometry without
    implying continuous measurement during a run.

    .. figure:: ../_images/adqc_quantum_walk_ring.png
        :name: adqcQuantumWalkRing
        :align: center
        :alt: A magnetization heatmap versus detector delay and displacement,
            beside a ring of sites colored using the same red-to-blue scale.
            Bands spread in opposite directions and form interference patterns.

        Quantum-walk dynamics on a ring. **Left:** Magnetization as a function
        of detector delay and displacement. The spreading bands and their
        interference reveal coherent dynamics. **Right:** A single-time view
        of the site magnetizations on the ring, using the same color scale.
        Red and blue denote opposite signs of magnetization. See [Des2026]_ for
        the related periodic-chain experiments.

*   **How disorder changes transport.** Study how irregularities in local
    energies affect the spread of excitations. In Anderson localization,
    disorder inhibits propagation through quantum interference [Des2026]_.
    :numref:`Figure %s <adqcManyBodyLocal>` illustrates disorder-dependent
    dynamics on a square-octagonal lattice, comparing no disorder
    (:math:`W=0`) with disorder of :math:`W=600` MHz (also labeled
    :math:`W=0.6` GHz in the lower plot).

    .. figure:: ../_images/adqc_many_body_local.png
        :name: adqcManyBodyLocal
        :align: center
        :alt: Square-octagonal lattices with 0 and 600 MHz disorder at 0
            and 26.09 nanoseconds. Below, imbalance approaches 0 without
            disorder but remains positive with disorder.

        Disorder-dependent retention of an initial excitation pattern.
        **Upper left:** Initial patterns for 0 and nonzero disorder.
        **Upper right:** Near-final patterns (after 26.09 ns of evolution).
        **Bottom:** Imbalance versus time for :math:`W=0` (blue) and :math:`W=0.6`
        GHz (red). The vertical axis measures retention of the initial pattern,
        not the disorder strength. Persistent imbalance over this time window
        alone does not establish many-body localization.

    In the upper-left pair of lattices, both systems begin with an alternating
    excitation pattern at :math:`t=0.00` ns. The upper-right pair shows the
    site-resolved pattern at :math:`t=26.09` ns. Without disorder, much of the
    initial contrast has disappeared. With disorder, more of that contrast
    remains.

    The lower plot quantifies the retained pattern through *imbalance*: the
    normalized difference between the excitation populations on initially
    excited and initially unexcited sites. An imbalance near one corresponds
    to the initial pattern; an imbalance near 0 indicates that the two
    groups have similar average populations. The blue curve approaches 0,
    while the red curve remains positive over the displayed time window. This
    indicates suppressed redistribution of excitations in the disordered
    system. The imbalance diagnostic is also used in [Des2026]_, whose
    Anderson-localization experiment uses a one-dimensional chain rather than
    the lattice shown here.

*   **How quantum materials are structured.** Study models of quantum
    materials, including topological insulators---materials that block
    electrical current through their interior but allow it to flow along their
    edges or surfaces. These boundary pathways can remain stable even when the
    material contains small imperfections because they arise from the
    material's overall quantum structure.

    Another quantum-material model, the Benalcazar-Bernevig-Hughes (BBH)
    model, represents a higher-order topological insulator as a grid of sites
    connected in a particular pattern. In two dimensions, this pattern can
    leave the interior and edges insulating while localizing protected states
    at the corners. In three dimensions, corner states can likewise occur
    while the interior, surfaces, and hinges remain insulating. ADQC has been
    used to realize one-, two-, and three-dimensional topological-insulator
    models and to characterize both their boundary states and the bulk
    topology that gives rise to them [Sat2026]_. Notably, as of the publication
    of [Sat2026]_, no other quantum computer has been able to simulate
    three-dimensional topological-insulator models.

    :numref:`Figure %s <adqcBbh3d>` compares the evolution of an excitation
    initialized at a corner of a three-dimensional BBH lattice for two
    coupling patterns. The left column uses :math:`(J_1,J_2)=(0.3,0.1)` GHz;
    the right column reverses the strengths to
    :math:`(J_1,J_2)=(0.1,0.3)` GHz. These settings illustrate the trivial and
    topological regimes, respectively: the former lacks a protected corner
    state, while the latter supports one. See Extended Data Figure 5 in
    [Sat2026]_ for the corresponding corner-excitation experiment.

    .. figure:: ../_images/adqc_bbh_3d.png
        :name: adqcBbh3d
        :width: 90 %
        :align: center
        :alt: Two cutaway cubic lattices with reversed coupling strengths at
            the beginning (0 ns) and near the end (19.625 ns) of the simulation.
            A corner excitation spreads in the left column but retains corner
            occupation in the right column.

        Corner-excitation dynamics in a three-dimensional BBH model.
        **Columns:** Trivial (left) and topological (right) coupling patterns.
        **Rows:** Initial occupation (top) and occupation after 19.625 ns
        (bottom). Darker colors indicate higher occupation on the logarithmic
        scale from :math:`10^{-2}` to :math:`10^0`. Retained corner occupation
        distinguishes the topological pattern from the trivial pattern.
        Related measurements are reported in Extended Data Figure 5 of
        [Sat2026]_.

    The upper row shows the initial distribution at :math:`t=0.000` ns; the
    lower row shows the near-final distribution at :math:`t=19.625` ns. The color
    scale represents occupation---the probability of finding the excitation at a
    site---with darker colors indicating larger values. The logarithmic scale
    makes small occupations visible alongside larger ones. (The cubes are
    cutaway views that expose interior sites, not lattices with a physical
    section removed.)

    In the left column, occupation at the initial corner is substantially
    reduced as the excitation spreads. In the right column, occupation
    remains concentrated near corners, illustrating the localization
    associated with the topological regime. Unlike disorder-induced
    localization, this effect arises from the programmed pattern of couplings.
    Corner retention is a dynamical signature; the bulk topology is
    characterized by additional measurements in [Sat2026]_.

Although the following applications have only been demonstrated with quantum
annealing, ADQC's additional dynamical controls could be applied to related
workflows:

*   **Artificial intelligence and machine learning.** Quantum-assisted
    generative models, including models that learn in discrete latent spaces,
    have been trained with quantum sampling and used to generate molecular
    candidates beyond the training data [Kho2018]_, [Vin2019]_, [Kun2026]_.

*   **Quantum hashing and blockchain.** A prototype proof-of-quantum-work
    blockchain has been demonstrated using quantum hashing operations; ADQC's
    dynamical controls could be investigated for related protocols [Ami2025]_.

Further Information
===================

*   *Analog-Digital Quantum Computing with Quantum Annealing Processors*
    [Des2026]_

*   *Measuring higher-order bulk topology in a programmable quantum simulator*
    [Sat2026]_

*   *Simulating Physics with Computers* [Fey1982]_