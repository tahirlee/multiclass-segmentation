import pickle

# Path to your pickle file
file_path = 'camvid_inform.pkl'

# Open and read the pickle file
with open(file_path, 'rb') as file:
    data = pickle.load(file)

# Print the contents
print(data)