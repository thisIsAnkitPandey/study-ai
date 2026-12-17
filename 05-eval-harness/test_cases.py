# TEST CASES — messy inputs + the answer we EXPECT for each one.
# Writing these by hand is the most important part of any eval:
# they define what "correct" means.

TEST_CASES = [
    {
        "input": "hi, this is Priya from Pune, call me on 98765 43210 or mail priya.k@gmail.com, need 3 boxes of green tea by friday",
        "expected": {"name": "Priya", "city": "Pune", "phone": "9876543210", "email": "priya.k@gmail.com", "product": "green tea", "quantity": 3},
    },
    {
        "input": "Rahul here from mumbai. pls send 2 packs of darjeeling tea. ph 91234-56789, rahul.m@yahoo.com",
        "expected": {"name": "Rahul", "city": "Mumbai", "phone": "9123456789", "email": "rahul.m@yahoo.com", "product": "darjeeling tea", "quantity": 2},
    },
    {
        "input": "Hello, I'm Sarah Lee (Bangalore). I'd like five boxes of chamomile tea. Reach me at sarah.lee@outlook.com or +91 98111 22334.",
        "expected": {"name": "Sarah Lee", "city": "Bangalore", "phone": "9811122334", "email": "sarah.lee@outlook.com", "product": "chamomile tea", "quantity": 5},
    },
    {
        "input": "order: 1 masala chai. -arjun, delhi, arjun99@gmail.com, 9000012345",
        "expected": {"name": "Arjun", "city": "Delhi", "phone": "9000012345", "email": "arjun99@gmail.com", "product": "masala chai", "quantity": 1},
    },
    {
        "input": "Good morning! This is Meera Iyer writing from Chennai. Could you deliver a dozen packets of jasmine tea? My number is 98400 98400 and email meera.iyer@gmail.com",
        "expected": {"name": "Meera Iyer", "city": "Chennai", "phone": "9840098400", "email": "meera.iyer@gmail.com", "product": "jasmine tea", "quantity": 12},
    },
    {
        "input": "need 4 oolong tea asap. call 8888877777. vikram, hyderabad. vik@gmail.com",
        "expected": {"name": "Vikram", "city": "Hyderabad", "phone": "8888877777", "email": "vik@gmail.com", "product": "oolong tea", "quantity": 4},
    },
    {
        "input": "Hi team, Anita from Kolkata here. Two boxes of assam tea please. anita.das@gmail.com / 97480 12345",
        "expected": {"name": "Anita", "city": "Kolkata", "phone": "9748012345", "email": "anita.das@gmail.com", "product": "assam tea", "quantity": 2},
    },
    {
        "input": "This is Karan (Jaipur). Ordering 10 tins of white tea. Phone: 99887-76655. Mail: karan.j@hotmail.com",
        "expected": {"name": "Karan", "city": "Jaipur", "phone": "9988776655", "email": "karan.j@hotmail.com", "product": "white tea", "quantity": 10},
    },
    {
        "input": "hey its neha. pune. 6 packets lemon tea. neha.s@gmail.com. no. 70000 11111",
        "expected": {"name": "Neha", "city": "Pune", "phone": "7000011111", "email": "neha.s@gmail.com", "product": "lemon tea", "quantity": 6},
    },
    {
        "input": "Dear Sir, kindly send three (3) packs of earl grey tea to Rohit Sharma, Lucknow. Contact: rohit.sharma@gmail.com, 0-9415012345",
        "expected": {"name": "Rohit Sharma", "city": "Lucknow", "phone": "9415012345", "email": "rohit.sharma@gmail.com", "product": "earl grey tea", "quantity": 3},
    },
]
