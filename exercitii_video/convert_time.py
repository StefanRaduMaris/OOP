

class TimeConvert():
    
    def __init__(self,hours,minutes):
        self.hours = hours
        self.minutes = minutes
        
    def __str__(self):
        return f'Hours : {self.hours} Minutes : {self.minutes}'

    def toMinutes(self):
        total_minutes = self.hours*60 + self.minutes 
        return total_minutes 
    
    def toHours(self):
        total_hours = self.minutes / 60 + self.hours 
        return total_hours

    def addTime(self,time):
        new_time_interval = self.toMinutes() + time.toMinutes() 
        print(new_time_interval)
        return new_time_interval
    
    def diffTime(self,time):
        diff_time = time.toMinutes() - self.toMinutes()
        print(diff_time)

t1 = TimeConvert(0,10)
t2 = TimeConvert(0,10)

t1.toHours()
t1.toMinutes()
t1.addTime(t2)
t1.diffTime(t2)