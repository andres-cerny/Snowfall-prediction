import scipy.io
import pandas as pd

def mat_to_single_csv(mat_file_path, csv_file_path):
    # Load the .mat file
    mat_data = scipy.io.loadmat(mat_file_path)
    
    # Initialize an empty dictionary to store DataFrame columns
    data_dict = {}

    # Iterate over each variable in the .mat file
    for var_name in mat_data:
        # Skip meta entries that start with '__'
        if var_name.startswith('__'):
            continue
        
        # Extract the data for the variable
        data = mat_data[var_name]
        print(data)

        # Flatten the data and add to the dictionary
        data_dict[var_name] = data.flatten() if data.ndim > 1 else data
    
    # Convert the dictionary to a pandas DataFrame
    #df = pd.DataFrame(data_dict)
    #
    ## Export the DataFrame to a CSV file
    #df.to_csv(csv_file_path, index=False)
    
    print(f"Conversion completed. CSV file is saved as {csv_file_path}.")



# Example usage:
mat_file_path = 'cardio.mat'
csv_file_path = 'cardio.csv'
mat_to_single_csv(mat_file_path, csv_file_path)