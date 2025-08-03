import random
import csv
import collections


def describe_dog(dog):
    description = ""
    for trait in dog:
        description = description + ("  " + trait + ": " + dog[trait] + "\n")
    print(description)


def breed_dogs(first_dog, second_dog, new_name):
    new_dog = {'name': new_name}
    for trait in first_dog:
        if is_genetic_trait(trait):
            new_dog[trait] = inherit_gene(first_dog[trait], second_dog[trait])
        if random.random() > 0.5:
            new_dog["sex"] = "male"
        else:
            new_dog["sex"] = "female"
    return new_dog


def inherit_gene(first_gene, second_gene):
    first_alleles = split_alleles(first_gene)
    second_alleles = split_alleles(second_gene)
    if random.random() > 0.5:
        new_gene = first_alleles[1]
    else:
        new_gene = first_alleles[0]
    if random.random() > 0.5:
        new_gene = new_gene + " " + second_alleles[1]
    else:
        new_gene = new_gene + " " + second_alleles[0]

    return new_gene


def split_alleles(gene):
    divider = gene.find(" ")
    alleles = [gene[0:divider], gene[divider + 1:]]
    return alleles


# iterate through the list of dogs and print their name and sex
def simple_list(dogs):
    for name, dog in dogs.items():
        print(" " + name + " " + dog["sex"])


def is_genetic_trait(name):
    if name[:6] == "trait_":
        return True
    else:
        return False


def random_dog(sex=None):
    new_dog = {}
    for trait in trait_list:
        new_trait = random.choice(trait_list[trait])
        if is_genetic_trait(trait):
            new_trait = new_trait + " " + random.choice(trait_list[trait])
        new_dog[trait] = new_trait
    if sex is None:
        pass
    else:
        new_dog['sex'] = sex
    new_dog['name'] = random.choice(dog_names[new_dog['sex']])
    return new_dog


# this is very complicated, it will load a list if dictionary items from the dog csv, trust me
with open('dogs.csv') as file:
    starting_dogs = [{k: v for k, v in row.items()}
                     for row in csv.DictReader(file, skipinitialspace=True)]

#Second try at loading the trait file
trait_list = collections.defaultdict(list)
for record in csv.DictReader(open('traits.csv')):
    for key, val in record.items():
        if val != '':
            trait_list[key].append(val)

#load the male and female dog names
dog_names = collections.defaultdict(list)
for name in csv.DictReader(open('names.csv')):
    for key, val in name.items():
        if val != '':
            dog_names[key].append(val)

dogs = {}
print("welcome to Genetics the game: Dog Edition!")
valid_choice = False  # we don't yet know what the user is doing
running = True  # this variable will keep the game running

dog_select = False
print("Genetics The Game: Dog Edition")
while not dog_select:
    for dog in starting_dogs:
        describe_dog(dog)
    choice = input("Which dog would you like to start with?")
    for dog in starting_dogs:
        if choice.lower() == dog["name"].lower():
            dogs[dog["name"]] = dog
            dog_select = True
            print("You adopted " + dog["name"])

while running:
    choice = input("What would you like to do? (See my dogs / quit / describe a dog / breed dogs / random dog)")
    if choice.lower() == "see my dogs":
        print("You have " + str(len(dogs)) + " dogs")
        simple_list(dogs)
    if choice.lower() == "quit":
        print("Good bye!")
        running = False
    if choice.lower() == "describe a dog":
        simple_list(dogs)
        found = False
        while not found:
            selected_dog = input("Please pick the dog to describe")
            for dog in dogs:
                if dog.lower() == selected_dog.lower():
                    found = True
                    describe_dog(dogs[dog])
            if not found:
                print("Sorry, we couldn't find that dog, please try again")
    if choice.lower() == "breed dogs":
        simple_list(dogs)
        first_breeding_pair = input("Which of your dogs would you like to breed?").capitalize()
        potential_dogs = {}
        i = 1
        count_of_dogs = 2
        while i <= count_of_dogs:
            first_breeding_pair_sex = dogs[first_breeding_pair]["sex"]
            new_dog_sex = "male"
            if first_breeding_pair_sex == "male":
                new_dog_sex = "female"
            new_dog = random_dog(new_dog_sex)
            print("Dog " + str(i) + ":" + new_dog['name'])
            describe_dog(new_dog)
            potential_dogs[new_dog['name']] = new_dog
            i += 1
        dog_selected = False
        while not dog_selected:
            second_breeding_pair = input("Select the dog you'd like to breed with").capitalize()
            for dog in potential_dogs:
                if second_breeding_pair.lower() == dog.lower():
                    dog_selected = True
            if not dog_selected:
                print("sorry, I didn't get that, please try again")
        new_dog_name = input("What would you like to name the new dog?").capitalize()
        dogs[new_dog_name] = breed_dogs(dogs[first_breeding_pair], potential_dogs[second_breeding_pair], new_dog_name)
        print("here's your new dog!")
        describe_dog(dogs[new_dog_name])
    if choice.lower() == "random dog":
        print("Here is a random male dog")
        describe_dog(random_dog())
    else:
        print("Please select a valid option")
