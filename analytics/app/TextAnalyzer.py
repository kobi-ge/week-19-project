
class TenMostCommon:
    def str_to_list(self, words: str) -> list:
        return words.split()
    
    def most_common_words(self, words: list) -> list:
        my_dict = {}
        for word in words:
            if word in my_dict:
                    my_dict[word] += 1
                    continue
            my_dict[word] = 1  
        return sorted(my_dict.items(), key=lambda x: x[1], reverse=True)

    def extract_10(self, words: list) -> list:
        words_list = []
        words_count = 0
        for word in words:
            words_list.append(word[0])
            words_count += 1
            if words_count == 10:
                break
        return words_list

    def run(self, words:str) -> list:
        words_list = self.str_to_list(words)
        most_common_list = self.most_common_words(words_list)
        top_10 = self.extract_10(most_common_list)
        return top_10
         
class WeaponsList:
    def read_file(self, file_path: str) -> str:
        with open(file_path) as file:
            return file.read()
    
    def str_to_list(self, text: str) -> list:
        return text.split()
          
    def words_that_match(self, weapons_list: list, data: list) -> list:
        matching_words = []
        for word in data:
            if word in weapons_list:
                matching_words.append(word)
        return matching_words
              
    def run(self, file_path: str, data: list) -> list:
        weapons = self.read_file(file_path)
        weapons_list = self.str_to_list(weapons)
        matching_words = self.words_that_match(weapons_list, data)
        return matching_words
    



