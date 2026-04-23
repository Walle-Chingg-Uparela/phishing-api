import joblib
import pandas as pd

# Cargar modelo una sola vez
modelo = joblib.load("model_deployment/phishing_clf.pkl")

keywords = ['https', 'login', '.php', '.html', '@', 'sign']

def preprocess(url: str):
    data = pd.DataFrame({'url': [url]})

    for keyword in keywords:
        data['keyword_' + keyword] = data.url.str.contains(keyword).astype(int)

    data['lenght'] = data.url.str.len() - 2

    domain = data.url.str.split('/', expand=True).iloc[:, 2]
    data['lenght_domain'] = domain.str.len()

    data['isIP'] = (domain.str.replace('.', '') * 1).str.isnumeric().astype(int)
    data['count_com'] = data.url.str.count('com')

    X = data.drop(['url'], axis=1)

    return X


def predict_proba(url: str):
    X = preprocess(url)
    proba = modelo.predict_proba(X)[0][1]  # probabilidad de phishing
    return float(proba)