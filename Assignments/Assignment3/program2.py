# Write a program to input any alphabet and check whether it is vowel or consonant.
ch=input('Enter alphabet:')
if(ch=='a' or ch=='i' or ch=='e' or ch=='o' or ch=='u'):
    print(f'{ch} is vowel.')
else:
    print(f'{ch} is consonant.')