import numpy as np
import qiskit as qs
from qiskit import QuantumCircuit as qc
from qiskit_machine_learning.neural_networks import EstimarorQNN
from qiskit.primitives import StatevectorEstimator as Estimator
from quiskit.quantum_info import SparsePauliOp
from qiskit import Parameter
from qiskit_machine_learning.utils import algorithm_globals as ag

# set seed, we can get the same random numbers each time
ag.random_seed = 42

# set parameters and  construct parameterized quantum circuit
qc1 = QuantumCircuit(1)
qc1.h(0)
qc1.ry(params1[0],0)
qc1.rx(params[1],0)
qc1.draw("mpl", style=clifford)

# create observable to define expectation value compute
observable1 = SparsePauliOp.from_list([("Y" * qc1_num_qubits, 1)])

# I have setup EstimarorQNN that takes in estimator, pass_manager, input_params, and weight_params
estimator = Estimator()
estimator_qnn = EstimatorQNN(
    circuit=qc1,
    observables=observable1,
    input_params=[params1[0]],
    weight_params=[params1[1]],
    estimator=estimator,
)
estimator_qnn

#SamplerQNN instantation