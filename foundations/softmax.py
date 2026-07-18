import numpy as np
from numpy.typing import NDArray


class Solution:

    def softmax(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        # z is a 1D NumPy array of logits
        # Hint: subtract max(z) for numerical stability before computing exp
        max_z = np.max(z)
        minused = z - max_z
        minused_exp = np.exp(minused)
        summed = np.sum(minused_exp)
        return np.round(np.true_divide(minused_exp, summed), 4)
