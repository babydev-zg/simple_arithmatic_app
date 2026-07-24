import random # adds random
import time # adds time

while True: #The loop which checks if it should coutinue or not.
    try: #this removes the value err and replaces it with my own err that does not crash it.
        first_number = float(input('What is the 1st number? ')) #asks the first number
        print('placing number in memory...') #extra prints for coolness
        time.sleep(1) #extra delay make it feel like it is "placing number in memory".
        secound_number = float(input('What is the 2nd number? ')) # does the same thing but for the 2nd one
        print('placing 2nd number in memory...')
        time.sleep(1)
        what_type = input('what do you chose, a for addition, b for subtraction , c for multiplication and d for division: ') #asks what operation you are going to use.
        time.sleep(1.5)

        if what_type.lower() in ['a', 'b', 'c', 'd']: #this checks whether you placed a,b,c,d

            if what_type.lower() == 'a': # the code for adding
                print('Calculating....')
                time.sleep(random.uniform(1,9))
                print(f'The anwser is {first_number + secound_number}')
                time.sleep(random.uniform(1,3))
                continue_or_not  = input('One more time or no, Y/n: ')
                if continue_or_not.lower() == 'y':# this if and elif checks whether to coutinue or stop
                    print('Reloading...')
                    time.sleep(random.uniform(1,3))
                    continue
                elif continue_or_not.lower() == 'n':
                    print('Closing the app...')
                    time.sleep(random.uniform(1,4))
                    break
            elif what_type.lower() == 'b': # the code for minus
                print('Calculating....')
                time.sleep(random.uniform(1,9))
                print(f'the anwser is {first_number - secound_number}')
                time.sleep(random.uniform(1,3))
                continue_or_not  = input('One more time or no, Y/n: ')
                if continue_or_not.lower() == 'y':
                    print('Reloading...')
                    time.sleep(random.uniform(1,3))
                    continue
                elif continue_or_not.lower() == 'n':
                    print('Closing the app...')
                    time.sleep(random.uniform(1,4))
                    break
            elif what_type.lower() == 'c': # the code for multiplication
                print('Calculating....')
                time.sleep(random.uniform(1,9))
                print(f'The anwser is {first_number * secound_number}')
                time.sleep(random.uniform(1,3))
                continue_or_not  = input('One more time or no, Y/n: ')
                if continue_or_not.lower() == 'y':
                    print('Reloading...')
                    time.sleep(random.uniform(1,3))
                    continue
                elif continue_or_not.lower() == 'n':
                    print('Closing the app...')
                    time.sleep(random.uniform(1,4))
                    break
            elif what_type.lower() == 'd':
                print('Calculating....')
                time.sleep(random.uniform(1,9))
                print(first_number / secound_number)
                time.sleep(random.uniform(1,3))
                continue_or_not  = input('One more time or no, Y/n: ')
                time.sleep(random.uniform(1,3))
                if continue_or_not.lower() == 'y':
                    print('Reloading...')
                    time.sleep(random.uniform(1,3))
                    continue
                elif continue_or_not.lower() == 'n':
                    print('Closing the app...')
                    time.sleep(random.uniform(1,4))
                    break
        else: # if you place other letters it asks to redo it.
            print('Pls place a for adding, b for minus, c for times and d to divide.')
            time.sleep(random.uniform(1,2))
            continue

    except ValueError: # when the err comes I placed it back with a print instead of a crashing err
        print('place a number pls.')
        time.sleep(random.uniform(1,3))







  