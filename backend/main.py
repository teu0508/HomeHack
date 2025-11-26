import pandas

csv_file_path = 'database/Copy of Housing_Pipeline_Long_List_External_Hackathon(Longlist).csv'

def load_data(file_path):
    """Load data from a CSV file into a pandas df"""
    try:
        data = pandas.read_csv(file_path, encoding='latin-1')
        return data
    except Exception as e:
        print(f"Error loading data: {e}")
        return None
    

data = load_data(csv_file_path)
if data is not None:
    print("Data loaded successfully")
    print(data.head())