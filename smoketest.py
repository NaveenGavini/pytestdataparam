import pytest
import json

with open("data.json") as f:
    mydata  = json.load(f)

def testcase1(browser):
    print("running testcase1 !!", browser)


def testcase2(browser):
    print("running testcase2 !!" , browser)



with open("data.json") as f:
    mydata  = json.load(f)


@pytest.mark.parametrize("jsondata", mydata)
def testcase3(jsondata):
    print(jsondata["name"] , "----" , jsondata["number"])
    print("running testcase ..with test data !!")


with open("data1.json") as f1:
    mydata1 = json.load(f1)

@pytest.mark.parametrize("tupdata", mydata1)
def testcase4(tupdata):
    print(tupdata)
    name, email  = tupdata
    print(name, email)

with open("data2.json") as f2:
    mydata2 = json.load(f2)

@pytest.mark.parametrize("mylist", mydata2)
def testcase5(mylist):
    print (mylist)
    print("running test case !!")


def testcase6():
    with open("data3.json") as f4:
        catdata = json.load(f4)
    
    print("bananas:",  catdata["fruits"]["bananas"])
    print("tv:", catdata["tv"]["lg"])
