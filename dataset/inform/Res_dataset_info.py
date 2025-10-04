import pickle
import numpy as np

dataset_info = {
    'mean': np.array([134.0269, 131.7629, 121.6248], dtype=np.float32),
    'std': np.array([62.7683, 61.1096, 61.5034], dtype=np.float32),
    'classWeights': np.array([2.0589, 6.0003, 8.3949, 8.4055, 9.0505, 9.2298,
                              10.1707, 6.3949, 9.1215, 3.5998, 10.4355], dtype=np.float32)
}

with open('dataset1_info.pkl', 'wb') as f:
    pickle.dump(dataset_info, f)
