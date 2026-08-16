import pickle

def load_user_session(file_path: str):
    # DANGEROUS: Unpickling untrusted data can lead to Remote Code Execution
    with open(file_path, 'rb') as f:
        session_data = pickle.load(f)
        
    return session_data
