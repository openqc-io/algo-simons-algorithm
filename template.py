"""Auto-generated template for simons-algorithm.

Migrated to four-axis model. QASM inlined so the sandbox (no file/network
access) can execute it without reading circuit.qasm at runtime.
"""


_QASM = "OPENQASM 2.0;\ninclude \"qelib1.inc\";\n// Simon's algorithm: 2-bit function with period s=\"11\"\n// f(00)=f(11)=10, f(01)=f(10)=01\n// q[0..1]: input register, q[2..3]: output register\nqreg q[4];\ncreg c[2];\n// Superpose input\nh q[0]; h q[1];\n// Oracle for f with period s=\"11\":\n// Copy q[0] -> q[2], q[1] -> q[3], q[0] XOR q[1] -> q[2]\ncx q[0],q[2];\ncx q[1],q[2];\ncx q[0],q[3];\n// Apply Hadamard to input register\nh q[0]; h q[1];\n// Measure input: gives y satisfying y.s = 0 mod 2\nmeasure q[0] -> c[0];\nmeasure q[1] -> c[1];\n"


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        return {
            "type": "circuit",
            "qasm_code": _QASM,
        }

    def interpret(self, raw_result, input_data):
        counts = raw_result.get("counts", {})
        total = sum(counts.values()) or 1
        probabilities = {state: c / total for state, c in counts.items()}
        return {
            "counts": counts,
            "probabilities": probabilities,
            "total_shots": total,
        }
