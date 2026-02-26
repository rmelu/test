"""from ucimlrepo import fetch_ucirepo 
  
# fetch dataset 
bank_marketing = fetch_ucirepo(id=222) 
  
# data (as pandas dataframes) 
X = bank_marketing.data.features 
y = bank_marketing.data.targets 
  
# metadata 
print(bank_marketing.metadata) 
  
# variable information 
print(bank_marketing.variables) 

# Dividi il dataset in training e test set
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

#preparo i dati per l'addestramento del modello di machine learning,
# in questo caso un modello di classificazione per il cancro al seno.
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer

categorical_cols = X.select_dtypes(include=['object']).columns

preprocess = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_cols)
    ],
    remainder='passthrough'
)

#scelgo un modello di classificazione, ad esempio un albero decisionale
from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier(random_state=42)


#creo una pipeline che combina il preprocessamento dei dati e l'addestramento del modello
from sklearn.pipeline import Pipeline
pipeline = Pipeline(steps=[
    ('preprocess', preprocess),
    ('model', model)
])

#addestro il modello
pipeline.fit(X_train, y_train)

#valuto le prestazioni del modello sul test set
from sklearn.metrics import accuracy_score

y_pred = pipeline.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
"""

from ucimlrepo import fetch_ucirepo 
  
# fetch dataset 
bank_marketing = fetch_ucirepo(id=222) # perche lo facciamo? 
#serve per scaricare il dataset "Bank Marketing" dal repository UCI Machine Learning Repository,
# che è un dataset comunemente utilizzato per problemi di classificazione. Il dataset contiene informazioni su campagne di marketing di una banca, e l'obiettivo è prevedere se un cliente sottoscriverà un deposito a termine 
#(term deposit) in base alle caratteristiche del cliente e delle campagne di marketing.    
  
# data (as pandas dataframes) 
X = bank_marketing.data.features 
y = bank_marketing.data.targets 
  
# metadata 
print(bank_marketing.metadata) 
  
# variable information 
print(bank_marketing.variables) 

# Dividi il dataset in training e test set
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# preparo i dati per l'addestramento del modello di machine learning
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer

categorical_cols = X.select_dtypes(include=['object']).columns

preprocess = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_cols)
    ],
    remainder='passthrough'
)

# scelgo un modello di classificazione, ad esempio un albero decisionale
from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier(random_state=42)

# creo una pipeline che combina il preprocessamento dei dati e l'addestramento del modello
from sklearn.pipeline import Pipeline
pipeline = Pipeline(steps=[
    ('preprocess', preprocess),
    ('model', model)
])

# addestro il modello
pipeline.fit(X_train, y_train.values.ravel())

# valuto le prestazioni del modello sul test set
from sklearn.metrics import accuracy_score

y_pred = pipeline.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))


# -------------------------------------------------------------
#   SEZIONE PER DISEGNARE L’ALBERO DECISIONALE (GRAFICA)
# -------------------------------------------------------------

from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt

# creo un modello ad albero (singolo)
tree_model = DecisionTreeClassifier(max_depth=4, random_state=42)

# pipeline con preprocess + albero
tree_pipeline = Pipeline(steps=[
    ('preprocess', preprocess),
    ('model', tree_model)
])

# addestro l'albero
tree_pipeline.fit(X_train, y_train.values.ravel())

# estraggo il modello addestrato
fitted_tree = tree_pipeline.named_steps['model']

# disegno l'albero
plt.figure(figsize=(25, 12))
plot_tree(
    fitted_tree,
    filled=True,
    feature_names=tree_pipeline.named_steps['preprocess'].get_feature_names_out(),
    class_names=['no', 'yes']
)
plt.title("Albero Decisionale - Bank Marketing")
plt.show()
