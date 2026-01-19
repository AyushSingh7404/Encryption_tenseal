from linmod import Linmodel
import phe as paillier
import json

def getData():
    with open('custData.json', 'r') as file:
        d = json.load(file)
        data = json.loads(d)
        return data

def computeData():
    data = getData()
    mycoef = Linmodel().getCoef()
    pk = data['public_key']
    pubkey = paillier.PaillierPublicKey(n=int(pk['n']))
    enc_nums_rec = [paillier.EncryptedNumber(pubkey, int(x[0]), int(x[1])) for x in data['values']]
    results = sum([mycoef[i] * enc_nums_rec[i] for i in range(len(mycoef))])
    return results, pubkey

def serializeData():
    results, pubkey = computeData()
    encrypted_data = {}
    encrypted_data['public_key'] = {'n': pubkey.n}
    encrypted_data['result'] = (str(results.ciphertext()), results.exponent)
    serialized = json.dumps(encrypted_data)
    return serialized

data = age, he, al, gen = [24, 4, 6, 1]
mycoef = Linmodel().getCoef()

print(sum([data[i]*mycoef[i] for i in range(len(data))]))

def main():
    datafile = serializeData()
    with open('servData.json', 'w') as file:
        json.dump(datafile, file)

if __name__ == '__main__':
    main()