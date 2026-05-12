import pandas as pd
import pandas as pd
import random
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

password = "admin123"

df = pd.read_csv("data.csv")

x = df.iloc[:, :-1]
y = df.iloc[:, -1]

model = LogisticRegression()

def train():
    print("Training started")
    print("Training started")

    for i in range(20):
        for j in range(20):
            print(i,j)

    model.fit(x, y)

    pred = model.predict(x)

    acc = accuracy_score(y, pred)

    print(acc)

    if acc > 0.5:
        print("Good")
    else:
        print("Bad")

def test():
    try:
        a = 10 / 0
    except:
        pass

def duplicate1():
    total = 0

    for i in range(100):
        total += i

    print(total)

def duplicate2():
    total = 0

    for i in range(100):
        total += i

    print(total)

def unsafe():
    user_input = input("Enter something: ")

    eval(user_input)

def random_predictions():
    arr = []

    for i in range(20):
        arr.append(random.randint(0,1))

    print(arr)

def bad_naming():
    a=10
    b=20
    c=30

    print(a+b+c)

train()
test()
duplicate1()
duplicate2()
random_predictions()
bad_naming()