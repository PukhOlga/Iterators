class FlatIterator:
    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
    def __iter__(self):
        self.cursor_outer = 0
        self.cursor_inner = -1
        return self
    def __next__(self):
        if self.cursor_inner < len(self.list_of_list[self.cursor_outer]):
            self.cursor_inner += 1
        if self.cursor_inner == len(self.list_of_list[self.cursor_outer]):
            self.cursor_inner = 0
            self.cursor_outer +=1
        if self.cursor_outer > len(self.list_of_list)-1:
            raise StopIteration
        return self.list_of_list[self.cursor_outer][self.cursor_inner]



