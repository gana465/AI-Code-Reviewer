def read_uploaded_file(uploaded_file):
    """
    Reads the uploaded file and returns its content.
    """
    return uploaded_file.read().decode("utf-8")