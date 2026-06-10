class RailFenceCipher:
    def __init__(self):
        pass

    def rail_fence_encrypt(self, plain_text, num_rails):
        # Ràng buộc 1: Kiểm tra đầu vào rỗng
        if not plain_text or not isinstance(plain_text, str):
            return ""
        
        # Ràng buộc 2: Kiểm tra num_rails hợp lệ
        if not isinstance(num_rails, int):
            raise ValueError("Key phải là số nguyên")
        
        # Ràng buộc 3: num_rails phải từ 2 đến độ dài plaintext
        if num_rails < 2:
            raise ValueError("Số rails phải >= 2")
        
        if num_rails > len(plain_text):
            raise ValueError(f"Số rails ({num_rails}) không được vượt quá độ dài plaintext ({len(plain_text)})")
        
        # Nếu tất cả ràng buộc OK, thực hiện mã hóa
        rails = [[] for _ in range(num_rails)]
        rail_index = 0
        direction = 1
        
        for char in plain_text:
            rails[rail_index].append(char)
            rail_index += direction
            
            if rail_index == 0 or rail_index == num_rails - 1:
                direction = -direction
        
        return ''.join(''.join(rail) for rail in rails)

    def rail_fence_decrypt(self, cipher_text, num_rails):
        # Ràng buộc tương tự
        if not cipher_text or not isinstance(cipher_text, str):
            return ""
        
        if not isinstance(num_rails, int):
            raise ValueError("Key phải là số nguyên")
        
        if num_rails < 2:
            raise ValueError("Số rails phải >= 2")
        
        if num_rails > len(cipher_text):
            raise ValueError(f"Số rails ({num_rails}) không được vượt quá độ dài ciphertext ({len(cipher_text)})")
        
        # Xử lý giải mã
        rail_lengths = [0] * num_rails
        rail_index = 0
        direction = 1
        
        for i in range(len(cipher_text)):
            rail_lengths[rail_index] += 1
            rail_index += direction
            
            if rail_index == 0 or rail_index == num_rails - 1:
                direction = -direction
        
        rails = []
        start = 0
        for length in rail_lengths:
            rails.append(list(cipher_text[start:start + length]))
            start += length
        
        plain_text = []
        rail_index = 0
        direction = 1
        
        for i in range(len(cipher_text)):
            if rails[rail_index]:
                plain_text.append(rails[rail_index].pop(0))
            
            rail_index += direction
            
            if rail_index == 0 or rail_index == num_rails - 1:
                direction = -direction
        
        return ''.join(plain_text)