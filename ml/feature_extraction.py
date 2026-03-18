def extract_features(url):

    url_length = len(url)
    dot_count = url.count(".")
    hyphen_count = url.count("-")
    has_https = 1 if url.startswith("https") else 0

    suspicious_words = ["free","win","offer","prize","click","bonus"]

    suspicious_word = 0
    for word in suspicious_words:
        if word in url.lower():
            suspicious_word = 1

    return [url_length, dot_count, hyphen_count, has_https, suspicious_word]