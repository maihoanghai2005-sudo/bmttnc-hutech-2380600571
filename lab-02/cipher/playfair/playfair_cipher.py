class PlayFairCipher:
    def __init__(self) -> None:
        pass

    def create_playfair_matrix(self, key):
        # Ràng buộc 1: Kiểm tra key không rỗng
        if not key or not isinstance(key, str):
            raise ValueError("Key không được để trống")
        
        # Ràng buộc 2: Key chỉ được chứa chữ cái (KHÔNG số, không ký tự đặc biệt)
        if not key.isalpha():
            raise ValueError("Key chỉ được chứa chữ cái (A-Z, a-z), không chứa số hoặc ký tự đặc biệt")
        
        # Xử lý key: viết hoa, thay J thành I, xóa khoảng trắng
        key = key.upper().replace("J", "I").replace(" ", "")
        
        # Loại bỏ ký tự trùng lặp
        key_set = []
        for char in key:
            if char not in key_set:
                key_set.append(char)
        
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
        matrix = key_set.copy()
        
        for letter in alphabet:
            if letter not in matrix:
                matrix.append(letter)
                if len(matrix) == 25:
                    break
        
        playfair_matrix = [matrix[i:i+5] for i in range(0, len(matrix), 5)]
        return playfair_matrix

    def find_letter_coords(self, matrix, letter):
        for row in range(len(matrix)):
            for col in range(len(matrix[row])):
                if matrix[row][col] == letter:
                    return row, col
        raise ValueError(f"Không tìm thấy ký tự '{letter}' trong ma trận")

    def prepare_text(self, text):
        # Ràng buộc: Text chỉ được chứa chữ cái
        if not text or not isinstance(text, str):
            raise ValueError("Text không được để trống")
        
        # Chỉ giữ lại chữ cái, bỏ số và ký tự đặc biệt
        text = ''.join([c for c in text if c.isalpha()])
        
        if not text:
            raise ValueError("Text không chứa ký tự chữ cái hợp lệ")
        
        text = text.upper().replace("J", "I")
        
        # Xử lý cặp trùng và độ dài lẻ
        prepared = []
        i = 0
        while i < len(text):
            char1 = text[i]
            char2 = text[i+1] if i+1 < len(text) else 'X'
            
            if char1 == char2:
                prepared.append(char1 + 'X')
                i += 1
            else:
                prepared.append(char1 + char2)
                i += 2
        
        # Nếu ghép xong vẫn lẻ, thêm X vào cuối
        result = ''.join(prepared)
        if len(result) % 2 != 0:
            result += 'X'
        
        # Tách thành cặp đôi
        pairs = [result[i:i+2] for i in range(0, len(result), 2)]
        return pairs

    def playfair_encrypt(self, plain_text, matrix=None, key=None):
        # Ràng buộc: Kiểm tra plain_text
        if not plain_text:
            raise ValueError("Plain text không được để trống")
        
        # Ràng buộc: plain_text chỉ chứa chữ cái
        if not plain_text.replace(" ", "").isalpha():
            raise ValueError("Plain text chỉ được chứa chữ cái và khoảng trắng")
        
        # Nếu truyền matrix thì dùng, không thì tạo từ key
        if matrix is None:
            if not key:
                raise ValueError("Cần cung cấp key hoặc matrix")
            matrix = self.create_playfair_matrix(key)
        
        pairs = self.prepare_text(plain_text)
        encrypted_text = ""
        
        for pair in pairs:
            if len(pair) != 2:
                continue
                
            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])
            
            if row1 == row2:  # Cùng hàng
                encrypted_text += matrix[row1][(col1 + 1) % 5]
                encrypted_text += matrix[row2][(col2 + 1) % 5]
            elif col1 == col2:  # Cùng cột
                encrypted_text += matrix[(row1 + 1) % 5][col1]
                encrypted_text += matrix[(row2 + 1) % 5][col2]
            else:  # Hình chữ nhật
                encrypted_text += matrix[row1][col2]
                encrypted_text += matrix[row2][col1]
        
        return encrypted_text

    def playfair_decrypt(self, cipher_text, matrix=None, key=None):
        # Ràng buộc: Kiểm tra cipher_text
        if not cipher_text:
            raise ValueError("Cipher text không được để trống")
        
        # Ràng buộc: cipher_text chỉ chứa chữ cái
        if not cipher_text.isalpha():
            raise ValueError("Cipher text chỉ được chứa chữ cái")
        
        if len(cipher_text) % 2 != 0:
            raise ValueError("Cipher text phải có độ dài chẵn")
        
        # Nếu truyền matrix thì dùng, không thì tạo từ key
        if matrix is None:
            if not key:
                raise ValueError("Cần cung cấp key hoặc matrix")
            matrix = self.create_playfair_matrix(key)
        
        # Đảm bảo cipher text chỉ có chữ cái
        cipher_text = ''.join([c for c in cipher_text.upper() if c.isalpha()])
        
        decrypted_text = ""
        
        for i in range(0, len(cipher_text), 2):
            if i+1 >= len(cipher_text):
                break
                
            char1 = cipher_text[i]
            char2 = cipher_text[i+1]
            
            row1, col1 = self.find_letter_coords(matrix, char1)
            row2, col2 = self.find_letter_coords(matrix, char2)
            
            if row1 == row2:  # Cùng hàng
                decrypted_text += matrix[row1][(col1 - 1) % 5]
                decrypted_text += matrix[row2][(col2 - 1) % 5]
            elif col1 == col2:  # Cùng cột
                decrypted_text += matrix[(row1 - 1) % 5][col1]
                decrypted_text += matrix[(row2 - 1) % 5][col2]
            else:  # Hình chữ nhật
                decrypted_text += matrix[row1][col2]
                decrypted_text += matrix[row2][col1]
        
        # Loại bỏ ký tự 'X' thừa
        result = []
        i = 0
        while i < len(decrypted_text):
            if i < len(decrypted_text) - 2 and decrypted_text[i] == decrypted_text[i+2]:
                result.append(decrypted_text[i])
                i += 1
            else:
                result.append(decrypted_text[i])
                i += 1
        
        # Xóa X cuối nếu có
        final_text = ''.join(result)
        if final_text.endswith('X') and len(final_text) > 1:
            if final_text[-2] != 'X':
                final_text = final_text[:-1]
        
        return final_text