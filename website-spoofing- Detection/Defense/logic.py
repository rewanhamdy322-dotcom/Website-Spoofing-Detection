from ml_model import predict_with_ml
from checks import *
def analyze_link(url):
    if not url.strip():
        return "من فضلك أدخل رابطاً أولاً."
    if not url.startswith('http'):
        url = 'http://' + url
    warnings = []
    if check_ip(url): warnings.append("Contains an IP address ")
    if check_length(url): warnings.append("URL Length exceeds 75 characters")
    if check_symbols(url): warnings.append("Contains suspicious symbols")
    if check_brand_spoof(url): warnings.append("Possible brand spoofing")
    if check_https(url): warnings.append("Lachs HTTPS encryption")
    features = [
        1 if check_length(url) else 0,
        1 if check_ip(url) else 0,
        1 if check_symbols(url) else 0,
        1 if check_https(url) else 0
    ]
    ml_says_fake = predict_with_ml(features)
    if ml_says_fake and len(warnings) == 0:
        warnings.append("Machine Learning model predicts this URL as suspicious")
    if len(warnings) > 0:
        reasons_text = "\n- ".join(warnings)
        return "WARNING: Suspicious URL detected!\n\nThe following indicators were found:\n- " + reasons_text
    else:
        return "SAFE: This URL appears to be legitimate."