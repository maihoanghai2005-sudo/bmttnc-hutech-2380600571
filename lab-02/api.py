from flask import Flask, request, jsonify
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher
app = Flask(__name__) 
#Caesar
caesar_cipher = CaesarCipher()

@app.route('/api/caesar/encrypt', methods=['POST'])
def caesar_encrypt():
    data = request.get_json()
    text = data['plain_text']
    key = data['key']
    
    try:
        key = int(key)
        # Ràng buộc: key phải trong khoảng 0-25
        if key < 0 or key > 25:
            return jsonify({'error': 'Key phải nằm trong khoảng 0 đến 25'}), 400
        
        encrypted_text = caesar_cipher.encrypt_text(text, key)
        return jsonify({'encrypted_text': encrypted_text})
    except ValueError:
        return jsonify({'error': 'Key phải là số nguyên'}), 400

@app.route('/api/caesar/decrypt', methods=['POST'])
def caesar_decrypt():
    data = request.get_json()
    text = data['cipher_text']
    key = data['key']
    
    try:
        key = int(key)
        # Ràng buộc: key phải trong khoảng 0-25
        if key < 0 or key > 25:
            return jsonify({'error': 'Key phải nằm trong khoảng 0 đến 25'}), 400
        
        decrypted_text = caesar_cipher.decrypt_text(text, key)
        return jsonify({'decrypted_text': decrypted_text})
    except ValueError:
        return jsonify({'error': 'Key phải là số nguyên'}), 400



# Vigenere
vigenere_cipher = VigenereCipher()

@app.route('/api/vigenere/encrypt', methods=['POST'])
def vigenere_encrypt():
    data = request.get_json()
    text = data.get('plain_text', '')
    key = data.get('key', '')
    
    # Kiểm tra plain_text không rỗng
    if not text:
        return jsonify({'error': 'Plain text không được để trống'}), 400
    
    # Kiểm tra key hợp lệ
    if not key or not isinstance(key, str):
        return jsonify({'error': 'Key không được để trống'}), 400
    
    if not key.isalpha():
        return jsonify({'error': 'Key chỉ được chứa chữ cái (A-Z, a-z), không chứa số hoặc ký tự đặc biệt'}), 400
    
    try:
        encrypted_text = vigenere_cipher.encrypt_text(text, key)
        return jsonify({'encrypted_text': encrypted_text})
    except ValueError as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/vigenere/decrypt', methods=['POST'])
def vigenere_decrypt():
    data = request.get_json()
    text = data.get('cipher_text', '')
    key = data.get('key', '')
    
    # Kiểm tra cipher_text không rỗng
    if not text:
        return jsonify({'error': 'Cipher text không được để trống'}), 400
    
    # Kiểm tra key hợp lệ
    if not key or not isinstance(key, str):
        return jsonify({'error': 'Key không được để trống'}), 400
    
    if not key.isalpha():
        return jsonify({'error': 'Key chỉ được chứa chữ cái (A-Z, a-z), không chứa số hoặc ký tự đặc biệt'}), 400
    
    try:
        decrypted_text = vigenere_cipher.decrypt_text(text, key)
        return jsonify({'decrypted_text': decrypted_text})
    except ValueError as e:
        return jsonify({'error': str(e)}), 400




# Railfence
railfence_cipher = RailFenceCipher()

@app.route('/api/railfence/encrypt', methods=['POST'])
def railfence_encrypt():
    data = request.get_json()
    text = data['plain_text']
    key = int(data['key'])
    
    try:
        encrypted_text = railfence_cipher.rail_fence_encrypt(text, key)
        return jsonify({'encrypted_text': encrypted_text})
    except ValueError as e:
        return jsonify({'error': str(e)}), 400  # Bad Request

@app.route('/api/railfence/decrypt', methods=['POST'])
def railfence_decrypt():
    data = request.get_json()
    text = data['cipher_text']
    key = int(data['key'])
    
    try:
        decrypted_text = railfence_cipher.rail_fence_decrypt(text, key)
        return jsonify({'decrypted_text': decrypted_text})
    except ValueError as e:
        return jsonify({'error': str(e)}), 400  # Bad Request


#Playfair
playfair_cipher = PlayFairCipher()

@app.route('/api/playfair/creatematrix', methods=['POST'])
def playfair_creatematrix():
    data = request.json
    key = data.get('key', '')
    
    # Kiểm tra key phải là chuỗi và chỉ chứa chữ cái
    if not isinstance(key, str) or not key.isalpha():
        return jsonify({'error': 'Key chỉ được chứa chữ cái (A-Z, a-z), không chứa số hoặc ký tự đặc biệt'}), 400
    
    try:
        playfair_matrix = playfair_cipher.create_playfair_matrix(key)
        return jsonify({"playfair_matrix": playfair_matrix})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.route('/api/playfair/encrypt', methods=['POST'])
def playfair_encrypt():
    data = request.get_json()
    text = data.get('plain_text', '')
    key = data.get('key', '')
    
    # Kiểm tra key phải là chuỗi và chỉ chứa chữ cái
    if not isinstance(key, str) or not key.isalpha():
        return jsonify({'error': 'Key chỉ được chứa chữ cái (A-Z, a-z), không chứa số hoặc ký tự đặc biệt'}), 400
    
    # Kiểm tra plain_text không rỗng
    if not text:
        return jsonify({'error': 'Plain text không được để trống'}), 400
    
    try:
        playfair_matrix = playfair_cipher.create_playfair_matrix(key)
        encrypted_text = playfair_cipher.playfair_encrypt(text, playfair_matrix)
        return jsonify({'encrypted_text': encrypted_text})
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'Lỗi: {str(e)}'}), 500

@app.route('/api/playfair/decrypt', methods=['POST'])
def playfair_decrypt():
    data = request.get_json()
    text = data.get('cipher_text', '')
    key = data.get('key', '')
    
    # Kiểm tra key phải là chuỗi và chỉ chứa chữ cái
    if not isinstance(key, str) or not key.isalpha():
        return jsonify({'error': 'Key chỉ được chứa chữ cái (A-Z, a-z), không chứa số hoặc ký tự đặc biệt'}), 400
    
    # Kiểm tra cipher_text không rỗng
    if not text:
        return jsonify({'error': 'Cipher text không được để trống'}), 400
    
    try:
        playfair_matrix = playfair_cipher.create_playfair_matrix(key)
        decrypted_text = playfair_cipher.playfair_decrypt(text, playfair_matrix)
        return jsonify({'decrypted_text': decrypted_text})
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'Lỗi: {str(e)}'}), 500


if __name__ == '__main__':
    app.run(host="0.0.0.0",port=5000,debug=True)