.. _qpu_analog_digital_quantum_computation:

===========================================
What Is Analog-Digital Quantum Computation?
===========================================

Analog-digital quantum computation (ADQC) on a |dwave_short| annealing quantum
processing unit (:term:`QPU`) unifies
:ref:`analog evolution <qpu_quantum_annealing_intro>` under a programmable,
time-independent many-body
:ref:`Hamiltonian <qpu_quantum_annealing_intro_hamiltonian>` with rapid
:ref:`gate-based <qpu_gate_model_intro>` initialization and readout. As opposed
to the :ref:`standard-anneal protocol <qpu_annealprotocol_standard>` wherein all
qubits follow the same annealing schedule, such gate-based processes are
implemented via layers of individually programmed single-qubit operations before
and after the analog evolution. Individually programming single-qubit operations
for both gate-based and analog operations is enabled via the experimental
:ref:`multicolor annealing <qpu_experimental_research_multicolor_annealing>`
feature.

With |dwave_short|'s ADQC protocol, you can perform mid-anneal excitation and
readout in arbitrary bases as well as explore quantum simulation on annealing
QPUs, including but not limited to studying the dynamics of non-integrable,
higher-dimensional interacting models, and the interplay of disorder and
interactions. Additionally, individual single-qubit rotations and measurements
enable Green's function extraction via many-qubit interferometry experiments.

|dwave_short|'s ADQC Protocol
=============================

|dwave_short|'s ADQC protocol consists of three layers: initialization, analog
evolution, and readout. Each layer consists of one or more qubits that
have the same anneal schedules applied to them. Initialization performs
system preparation; analog evolution performs system evolution; and readout
performs system measurement. Such qubits are known as *source*, *target*, and
*detector* qubits, respectively. For a diagram showing the physical layout of
source, target, and detector qubits, see :numref:`Figure %s <mca3QubitSetup>`.

You control the annealing schedules for qubits via annealing lines.
:numref:`Figure %s <analog-dig-per-line-ctrl>` shows an abstracted layout
of the annealing lines for the source, target, and detector qubits.\ [#]_
Anneal schedules :math:`s^{\alpha}(t)` are controlled independently on several
annealing lines :math:`\alpha`;\ [#]_ that is, one or more lines control the
source and detector qubits; the remaining lines control the target qubits.
Couplers connect the targets to one another and connect source and detector
qubits to the targets on which they operate. Thus, source qubits initialize the
target qubits, and detector qubits select the measurement bases for readout.

.. figure:: ../_images/analog_dig_per_line_ctrl.svg
    :name: analog-dig-per-line-ctrl
    :alt: Annealing control lines in the |dwave_short| ADQC protocol
    :scale: 200%

    Annealing control lines in the |dwave_short| ADQC protocol. The annealing
    lines are color-coded to identify the lines that control each stage's qubits.
    
:numref:`Figure %s <analog-dig-evo>` shows the annealing-line assignments and
the protocol's three stages as follows:

**Prepare.** The protocol begins with all qubits at :math:`s^{\alpha}(0)=0`,
where :math:`{\alpha}` represents the anneal schedule for each qubit. Source
qubits are prepared in known states by forward annealing their lines to
:math:`s^{\mathrm{source}}=1` in the presence of polarizing biases. The target
lines advance to :math:`s^{\mathrm{target}}=s^*`. Rapidly quenching the source
lines back to :math:`s^{\mathrm{source}}=0` implements the gate-based
initialization and begins the free evolution of the targets.

**Evolve.** The target qubits are forward annealed to :math:`s^*` for evolution
time :math:`t` and the target qubits evolve under the time-independent many-body
Hamiltonian :math:`H_{\mathrm{target}}(s^*)`.

**Measure.** After the selected evolution time, the detector lines rapidl
quench the detector qubits to :math:`s^{\mathrm{detector}}=1`. Each detector
couples to its corresponding target and maps the selected target observable to
the detector's flux state. Static flux biases and calibrated timing shifts
select the measurement vector. Detector sampling estimates the target
magnetization in that basis.

.. figure:: ../_images/analog_dig_evo.svg
    :align: center
    :name: analog-dig-evo
    :alt: Per-line control and the prepare, evolve, and measure stages of
        |dwave_short|'s ADQC protocol.
    :width: 50%

    Per-line control and |dwave_short|'s ADQC protocol's three stages. The top
    panel shows source, target, and detector qubits assigned to independently
    controlled annealing lines. The bottom panel shows the associated schedules
    for gate-based initialization, analog evolution, and gate-based readout.

Importantly, setting the static flux biases on source and detector qubits
selects the initialization and measurement vectors, respectively. Because
evolution under :math:`H_0` produces a time-dependent :math:`z`-rotation in the fixed
Bloch-sphere reference-frame of the QPU, anneal offsets on the source and target
qubits can shift the timing of excitation and detection. In the weak-coupling
regime, these timing shifts allow the azimuthal angles :math:`\varphi_s` and
:math:`\varphi_d` to be tuned independently of the polar angles.

.. [#]  See also
    :numref:`Figure %s <multicoloredAnnealZ6Lines>` for an illustration of
    annealing lines on the :ref:`Zephyr <topology_intro_zephyr>` :math:`Z_6`
    topology.

.. [#]  The available line assignments and schedule controls are QPU dependent.

Analog Evolution Under the Target Hamiltonian
---------------------------------------------

During the **Evolve** stage, the target annealing lines hold the target qubits
at :math:`s^{\mathrm{target}}=s^*`. Because their anneal schedules are fixed
during this interval, the target qubits evolve under the time-independent
many-body Hamiltonian :math:`H_{\mathrm{target}}(s^*)`. The source
and detector qubits remain at :math:`s=0`, where :math:`B(0)\approx 0`, and are
effectively decoupled from the target system.

:math:`H_{\mathrm{target}}(s^*)` is the QPU transverse-field Ising Hamiltonian
restricted to the target qubits and evaluated at their operating points. The
programmed :math:`h_i` and :math:`J_{i,j}` specify the longitudinal fields and
couplings, while :math:`A(s_i)` and :math:`B(s_i)` set their energy scales. See
:ref:`QA Implementation <qpu_qa_implementation>` for the QPU Hamiltonian and
:ref:`Energy Scales <qpu_energy_scales>` for the annealing functions
:math:`A(s)` and :math:`B(s)`.

Per-qubit anneal offsets change both :math:`A(s_i)` and :math:`B(s_i)`.
Consequently, an offset used to tune a target-qubit energy also changes the
coupling energies incident on that qubit. See
:ref:`Anneal Offsets <qpu_qa_anneal_offsets>` for these effects and their
compensation.

.. note:: In the weak-coupling regime, the target Hamiltonian is well described
    by an effective isotropic Heisenberg XY Hamiltonian, which provides the
    model for the spin-exchange, transport, and localization experiments.

Measuring Quantum Dynamics
--------------------------

Gate-based readout in a programmable basis provides measurements of target-qubit
magnetization. Repeating the protocol over evolution time, target location, and
measurement basis produces spatio-temporal magnetization and correlation functions.
For example, these measurements can resolve single-qubit Larmor precession,
coherent spin exchange, and excitation propagation. In a chain experiment,
[Des2026]_ the measured :math:`\sigma^x` magnetization is proportional to a
retarded Green's function, and its space-time Fourier transform yields the
excitation dispersion. Measurements in the :math:`\sigma^z` basis track
excitation transport, while the imbalance of an initialized-spin-density wave
characterizes localization. Measurements in a complete set of bases are, in
principle, sufficient for state tomography.

Further Information
===================

*   Analog-Digital Quantum Computing with Quantum Annealing Processors [Des2026]_

*   Measuring higher-order bulk topology in a programmable quantum simulator
    [Sat2026]_