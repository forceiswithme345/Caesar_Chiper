# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
alph_list =['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
enc_list=[];denc_list=[]
def encrypt(input_str,chiper):
    # Use a breakpoint in the code line below to debug your script.
    # print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.
    i=0
    for char in input_str:
        cur_index = int(alph_list.index(char))
        new_index =cur_index+chiper
        if new_index >26:
            while new_index >26:
                new_index=new_index-26
        # print(f"new index is {new_index}")
        # enc_list[0]="a"
        enc_list.append(alph_list[new_index])
        i += 1
    str_from_list = ''.join(enc_list)
    print(str_from_list)


def decrypt(input_str,chiper):
    print("decrypt")
    i = 0
    for char in input_str:
        cur_index = int(alph_list.index(char))
        new_index = cur_index - chiper
        if new_index < 0:
            while new_index < 0:
                new_index = 26 + new_index

        # print(f"new index is {new_index}")
        # enc_list[0]="a"
        denc_list.append(alph_list[new_index])
        i += 1
    str_from_listt = ''.join(denc_list)
    print(str_from_listt)

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    # print(len(alph_list))
    choice = input("Choose encryption [E] or decryption [D]: ")
    input_str= input("Please enter string to encrypt or decryption: ").lower()
    chiper = int(input("Please enter chiper integer: "))

    if choice =="E":
     encrypt(input_str,chiper)
    elif choice =="D":
     decrypt(input_str,chiper)


# See PyCharm help at https://www.jetbrains.com/help/pycharm/
