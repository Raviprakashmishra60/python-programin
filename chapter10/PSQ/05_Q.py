
# class Train:

#     def book(self, trainNo, fro, to):
#         print(f"Ticket booked for train number {trainNo} from {fro} to {to}")

#     def getStatus(self, trainNo):
#         print(f"Train number {trainNo} is running on time.")

#     def getFare(self, trainNo, fro, to):
#         print(f"Ticket fare in train number {trainNo} from {fro} to {to} is Rs. 500")


# t = Train()

# t.book(12345, "Delhi", "Lucknow")
# t.getStatus(12345)
# t.getFare(12345, "Delhi", "Lucknow")


from random import randint

class Train:

    def __init__(self, trainNo):
        self.trainNo = trainNo

    def book(self, fro, to):
        print(f"Ticket is booked in train no: {self.trainNo} from {fro} to {to}")

    def getStatus(self):
        print(f"Train no: {self.trainNo} is running on time")

    def getFare(self, fro, to):
        print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is Rs. {random.randint(222, 5555)}")


t = Train(12399)

t.book("Rampur", "Delhi")
t.getStatus()
t.getFare("Rampur", "Delhi")
