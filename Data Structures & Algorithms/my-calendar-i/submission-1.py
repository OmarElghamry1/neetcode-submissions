







class MyCalendar:
    
    def __init__(self):
        self.events = []
        

    def book(self, startTime: int, endTime: int) -> bool:
        for old_start, old_end in self.events: 
            if not (old_end <= startTime or endTime <= old_start): 
                return False
        self.events.append((startTime, endTime))
        return True
        


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)