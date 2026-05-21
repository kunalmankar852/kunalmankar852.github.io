import numpy as np

# Simulation of Federated Learning with Differential Privacy
# ε = 5 (Privacy budget)

class IoTNode:
    def __init__(self, node_id, data_samples):
        self.node_id = node_id
        self.data_samples = data_samples
        self.model_weights = np.random.rand(5) # Simplified weights (5 features)

    def train_local(self):
        # Simulate local training by adding small random noise to weights
        self.model_weights += np.random.normal(0, 0.01, 5)
        print(f"Node {self.node_id}: Local training complete.")

    def apply_differential_privacy(self, epsilon=5.0):
        # Laplacian noise for ε-differential privacy
        sensitivity = 1.0
        beta = sensitivity / epsilon
        noise = np.random.laplace(0, beta, 5)
        self.model_weights += noise
        print(f"Node {self.node_id}: Applied Differential Privacy (ε={epsilon}).")
        return self.model_weights

class FederatedServer:
    def __init__(self):
        self.global_weights = np.zeros(5)

    def aggregate_weights(self, client_weights):
        # Federated Averaging (FedAvg)
        self.global_weights = np.mean(client_weights, axis=0)
        print("Server: Global weights updated via FedAvg.")
        return self.global_weights

def run_simulation():
    print("Starting Federated Learning Simulation for IoT IDS...")

    # Initialize nodes
    nodes = [IoTNode(i, 1000) for i in range(3)]
    server = FederatedServer()

    for round in range(1, 4):
        print(f"\n--- Round {round} ---")
        client_updates = []
        for node in nodes:
            node.train_local()
            # Apply DP before sharing to server
            obfuscated_weights = node.apply_differential_privacy(epsilon=5.0)
            client_updates.append(obfuscated_weights)

        # Server aggregates
        global_weights = server.aggregate_weights(client_updates)

        # Broadcast global weights back to nodes
        for node in nodes:
            node.model_weights = global_weights.copy()

    print("\nSimulation complete.")
    print(f"Final Global Weights: {global_weights}")

if __name__ == "__main__":
    run_simulation()
