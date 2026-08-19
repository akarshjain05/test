import hashlib

def hash_user_password(password: str):
    # DANGEROUS: MD5 is obsolete and vulnerable to collision attacks
    hasher = hashlib.md5()
    hasher.update(password.encode('utf-8'))
    return hasher.hexdigest()
