import phe as paillier
import json

def storeKeys():
    public_key, private_key = paillier.generate_paillier_keypair()
    keys = {}
    keys['public_key'] = {'n': public_key.n}
    keys['private_key'] = {'p': private_key.p, 'q': private_key.q}
    with open('custKeys.json', 'w') as f:
        json.dump(keys, f)

# storeKeys()    uncomment it to generate and store keys for the first time

def getKeys():
    with open('custKeys.json', 'r') as file:
        keys = json.load(file)
        pub_key = paillier.PaillierPublicKey(n=int(keys['public_key']['n']))
        priv_key = paillier.PaillierPrivateKey(
            pub_key,
            keys['private_key']['p'],
            keys['private_key']['q']
        )
        return pub_key, priv_key

def serializeData(public_key, data):
    encrypted_data_list = [public_key.encrypt(x) for x in data]
    encrypted_data = {}
    encrypted_data['public_key'] = {'n': public_key.n}
    encrypted_data['values'] = [(str(x.ciphertext()), x.exponent) for x in encrypted_data_list]
    serialized = json.dumps(encrypted_data)
    return serialized

def loadAnswer():
    with open('servData.json', 'r') as file:
        ans = json.load(file)
        answer = json.loads(ans)
        return answer

pub_key, priv_key = getKeys()
data = age, he, al, gen = [24, 4, 6, 1]
serializeData(pub_key, data)
datafile = serializeData(pub_key, data)
with open('custData.json', 'w') as file:
    json.dump(datafile, file)

answer_file = loadAnswer()
answer_key = paillier.PaillierPublicKey(n=int(answer_file['public_key']['n']))
answer = paillier.EncryptedNumber(answer_key, int(answer_file['result'][0]), int(answer_file['result'][1]))
if (answer_key == pub_key):
    print(priv_key.decrypt(answer))