#project :

info={}
def add_contact():
    while True:
        contact_id=input('Enter a contact ID')
        if contact_id.isdigit():
            contact_id=int(contact_id)
            break
        else:
            print('Please Enter the right ID')
    name=input('please type a name')
    while True:
        phone_number=input('Enter phone number:')
        if phone_number.isdigit():
            phone_number=int(phone_number)
            break
        else:
            print('Please Enter the right phone number')
    info['contact_ID']=contact_id
    info['name']=name
    info['phone_number']=phone_number
    print(f'{info['name']} was added successfully....')


def view_contact():
    for key,value in info.items():
        print(f'{key}:{value}')


def edit_contact():
    while True:
        edited_contact_id = input('Enter an ID:')
        if edited_contact_id.isdigit():
            edited_contact_id = int(edited_contact_id)
            if edited_contact_id== info['contact_ID']:
               break
            else:
                print('Please enter the right id to edit')
        else:
            print('Please Enter the right ID')
    edited_name = input('please type a name')
    while True:
        edited_phone_number = input('Enter phone number:')
        if edited_phone_number.isdigit():
            edited_phone_number = int(edited_phone_number)
            break
        else:
            print('Please Enter the right phone number')
    info['contact_ID'] = edited_contact_id
    info['name'] = edited_name
    info['phone_number'] = edited_phone_number
    print(f'{info['name']} was edited successfully....')
while True:
    while True:
         print('Contact Management\n1.Add a contact\n2.View a contact\n3.Edit a contact\n4.Exit...')
         choice=input('Enter a choice')
         if choice.isdigit():
             choice=int(choice)
             if 1<=int(choice)<=4:
                 break
             else:
                 print('Please enter the right choice')
         else:
             print('Please enter the right choice')
    if choice==1:
        add_contact()
    elif choice==2:
        view_contact()
    elif choice==3:
        edit_contact()
    elif choice==4:
        print('Exiting the program....')
        break





















#project:
information={

}
name=input('what is your name')
nationality=input('Where are you from')
age=input('How old are you?')
information['name']=name
information['age']=age
information['Nationality']=nationality
information['thank_the user']='Thank you for using the program'
for key,value in information.items():
    print(f'{key}:{value}')


#Project:
students={1:'Martin',
          2:'Ramos',
          3:'Jack',
          4:'Nada',
          5:'Selena'

 }
#the first way for solving:
#for key,value in students.items():
    #print(f'Students ID:\n{key}\nStudent Name:\n{value}\n------------')


# Here is the second one:
for value in students:
    print(f'Students ID:\n{value}\nStudents name:\n{students[value]}\n----------')