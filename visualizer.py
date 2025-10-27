import matplotlib.pyplot as plt
import numpy as np

def plot_probabilities(probabilities):
    states = [f"|{bin(i)[2:].zfill(int(np.log2(len(probabilities))))}⟩" for i in range(len(probabilities))]
    plt.bar(states, probabilities)
    plt.title("Measurement Probabilities")
    plt.ylabel("Probability")
    plt.xlabel("State")
    plt.show()
