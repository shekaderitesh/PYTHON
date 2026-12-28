def Display(Name, Marks, Age):
    print("Student name: ",Name)
    print("Student marks: ",Marks)
    print("Student age: ",Age)

def main():
    Display(Age=34,Name="Rahul",Marks=78.90)

   # Display(Name="Pooja",Age=36,90.89)    ->Not allowed
    
if __name__ == '__main__':
    main()    