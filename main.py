import pennylane as qml
from pennylane.measurements import shots
# import qiskit as qk
# from qiskit.providers import backend
from fake_vlq import FakeVLQ

vlq=FakeVLQ()

print(vlq.physical_qubits)

def main():
    dev = qml.device('qiskit.aer', wires=vlq.physical_qubits[:-1])

    @qml.qnode(dev, shots=10000)
    def circuit(x1, x2):
        qml.templates.AngleEmbedding(x1, wires=['QB1'])
        qml.adjoint(qml.templates.AngleEmbedding)(x2, wires=['QB1'])
        return qml.expval(qml.PauliX(wires=['QB1']))

    print(circuit([1],[1]))
    
if __name__ == "__main__":
    main()

