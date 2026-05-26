import hashlib
import datetime


# ---------------- BLOCK CLASS ----------------

class Block:

    def __init__(self, index, voter_id, candidate, previous_hash):
        self.index = index
        self.timestamp = str(datetime.datetime.now())
        self.voter_id = voter_id
        self.candidate = candidate
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        data = (
                str(self.index)
                + self.timestamp
                + str(self.voter_id)
                + self.candidate
                + self.previous_hash
        )

        return hashlib.sha256(data.encode()).hexdigest()

    # ---------------- BLOCKCHAIN CLASS ----------------


class Blockchain:

    def __init__(self):

        self.chain = []
        self.voted_students = []

        self.create_genesis_block()

    def create_genesis_block(self):

        genesis = Block(
            0,
            0,
            "Genesis",
            "0"
        )

        self.chain.append(genesis)

    def get_last_block(self):

        return self.chain[-1]

    def add_vote(self, voter_id, candidate):

        if voter_id in self.voted_students:
            print("\nStudent already voted!")
            return

        previous_block = self.get_last_block()

        new_block = Block(
            len(self.chain),
            voter_id,
            candidate,
            previous_block.hash
        )

        self.chain.append(new_block)

        self.voted_students.append(voter_id)

        print("\nVote Added Successfully!")

    def display_chain(self):

        print("\n========== BLOCKCHAIN ==========")

        for block in self.chain:
            print("\n------------------------------")
            print("Block Number :", block.index)
            print("Student ID   :", block.voter_id)
            print("Candidate    :", block.candidate)
            print("Timestamp    :", block.timestamp)
            print("Previous Hash:", block.previous_hash)
            print("Current Hash :", block.hash)

    def count_votes(self):

        results = {}

        for block in self.chain[1:]:

            candidate = block.candidate

            if candidate in results:
                results[candidate] += 1
            else:
                results[candidate] = 1

        print("\n========== RESULTS ==========")

        for candidate, votes in results.items():
            print(candidate, "=", votes)

    def verify_chain(self):

        for i in range(1, len(self.chain)):

            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.calculate_hash():
                return False

            if current.previous_hash != previous.hash:
                return False

        return True

    # ---------------- MAIN PROGRAM ----------------


blockchain = Blockchain()

while True:

    print("\n========== UNIVERSITY VOTING SYSTEM ==========")

    print("1. Cast Vote")
    print("2. View Blockchain")
    print("3. Election Results")
    print("4. Verify Blockchain")
    print("5. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":

        print("\nAvailable Student IDs:")
        print("1")
        print("2")
        print("3")

        voter_id = input("\nEnter Student ID: ")

        print("\nCandidates")
        print("1. Ali")
        print("2. Ahmed")
        print("3. Sara")

        candidate_choice = input("Select Candidate: ")

        if candidate_choice == "1":
            candidate = "Ali"

        elif candidate_choice == "2":
            candidate = "Ahmed"

        elif candidate_choice == "3":
            candidate = "Sara"

        else:
            print("Invalid Candidate")
            continue

        blockchain.add_vote(voter_id, candidate)


    elif choice == "2":

        blockchain.display_chain()


    elif choice == "3":

        blockchain.count_votes()


    elif choice == "4":

        if blockchain.verify_chain():

            print("\nBlockchain is Secure")

        else:

            print("\nBlockchain has been Tampered!")


    elif choice == "5":

        print("\nExiting System...")
        break

    else:

        print("\nInvalid Choice")