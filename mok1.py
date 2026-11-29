print(f'Mokytoja atsakinėkit į klausimus TAIP arba NE arba skaičiumi')
mokat = input(':')
for i in range(999999999):
    if mokat == 'TAIP':
        print(f'gerai tesiam')
        break
    else:
        print(f'prasau ivesti:TAIP; kad testume')
        mokat = input(':')
print(f'Mokytoja ar mano darbas vertas 10?')
mokat = input(':')
if mokat == 'TAIP':
    print(f'ačiū mokytoja, ar tai reiškia kad gausiu 10?')
    mokat = input(':')
    if mokat == 'TAIP':
        print(f'ačiū mokytoja už dešimtuka!')
    else:
        print(f'mokytoja jūs melagė!')
else:
    print(f'mokytoja ar mano darbas vertas 9?')
    mokat = input(':')
    if mokat == 'TAIP':
        print(f'mokytoja ar galite tada dėl šito darbo pakelti iki 10?')
        mokat = input(':')
        if mokat == 'TAIP':
            print(f'ačiū mokytoja už dešimtuka!')
        else:
            print(f'ai nu ir devintukas gerai')
    else:
        print(f'mokytoja ar mano darbas vertas 8?')
        mokat = input(':')
        if mokat == 'TAIP':
            print(f'mokytoja ar galite tada dėl šito darbo pakelti iki 10?')
            mokat = input(':')
            if mokat == 'TAIP':
                print(f'ačiū mokytoja už dešimtuka!')
            else:
                print(f'o iki 9?')
                mokat = input(':')
                if mokat == 'TAIP':
                    print(f'nu ir devintukas gerai')
                else:
                    print(f'nu mokytoja prasau bent 9')
                    mokat = input(':')
                    if mokat == 'TAIP':
                        print(f'ačiū mokytoja už devynetuka')
                    else:
                        print(f'supratau')
        else:
            for i in range(9999999999):
                print(f'kiek mano darbas vertas?')
                mokat = input(':')
                if mokat == '7':
                    print(f'mokytoja ar galite tada dėl šito darbo pakelti iki 10?')
                    mokat = input(':')
                    if mokat == 'TAIP':
                        print(f'ačiū mokytoja už dešimtuka!')
                        break
                    else:
                        print(f'o iki 9?')
                        mokat = input(':')
                        if mokat == 'TAIP':
                            print(f'nu ir devynetukas gerai')
                            break
                        else:
                            print(f'o iki 8?')
                            if mokat == 'TAIP':
                                print(f'aštuntukas... gerai')
                                break
                            else:
                                print(f'nu gerai iki...')
                                break
                elif mokat == '6':
                    print(f'mokytoja ar galite tada dėl šito darbo pakelti iki 10?')
                    mokat = input(':')
                    if mokat == 'TAIP':
                        print(f'ačiū mokytoja už dešimtuka!')
                        break
                    else:
                        print(f'o iki 9?')
                        mokat = input(':')
                        if mokat == 'TAIP':
                            print(f'nu ir devynetukas gerai')
                            break
                        else:
                            print(f'o iki 8?')
                            if mokat == 'TAIP':
                                print(f'aštuntukas... gerai')
                                break
                            else:
                                print(f'nu gerai iki...')
                                break
                elif mokat == '5':
                    print(f'mokytoja ar galite tada dėl šito darbo pakelti iki 10?')
                    mokat = input(':')
                    if mokat == 'TAIP':
                        print(f'ačiū mokytoja už dešimtuka!')
                        break
                    else:
                        print(f'o iki 9?')
                        mokat = input(':')
                        if mokat == 'TAIP':
                            print(f'nu ir devynetukas gerai')
                            break
                        else:
                            print(f'o iki 8?')
                            if mokat == 'TAIP':
                                print(f'aštuntukas... gerai')
                                break
                            else:
                                print(f'nu gerai iki...')
                                break
                elif mokat == '4':
                    print(f'mokytoja ar galite tada dėl šito darbo pakelti iki 10?')
                    mokat = input(':')
                    if mokat == 'TAIP':
                        print(f'ačiū mokytoja už dešimtuka!')
                        break
                    else:
                        print(f'o iki 9?')
                        mokat = input(':')
                        if mokat == 'TAIP':
                            print(f'nu ir devynetukas gerai')
                            break
                        else:
                            print(f'o iki 8?')
                            if mokat == 'TAIP':
                                print(f'aštuntukas... gerai')
                                break
                            else:
                                print(f'nu gerai iki...')
                                break
                elif mokat == '3':
                    print(f'mokytoja ar galite tada dėl šito darbo pakelti iki 10?')
                    mokat = input(':')
                    if mokat == 'TAIP':
                        print(f'ačiū mokytoja už dešimtuka!')
                        break
                    else:
                        print(f'o iki 9?')
                        mokat = input(':')
                        if mokat == 'TAIP':
                            print(f'nu ir devynetukas gerai')
                            break
                        else:
                            print(f'o iki 8?')
                            if mokat == 'TAIP':
                                print(f'aštuntukas... gerai')
                                break
                            else:
                                print(f'nu gerai iki...')
                                break
                elif mokat == '2':
                    print(f'mokytoja ar galite tada dėl šito darbo pakelti iki 10?')
                    mokat = input(':')
                    if mokat == 'TAIP':
                        print(f'ačiū mokytoja už dešimtuka!')
                        break
                    else:
                        print(f'o iki 9?')
                        mokat = input(':')
                        if mokat == 'TAIP':
                            print(f'nu ir devynetukas gerai')
                            break
                        else:
                            print(f'o iki 8?')
                            mokat = input(':')
                            if mokat == 'TAIP':
                                print(f'aštuntukas... gerai')
                                break
                            else:
                                print(f'mokytoja kiek yra:\n1 + 1 = _')
                                mokat = input(':')
                                if mokat == '2':
                                    print(f'teisingai')
                                    print(f'gerai o kaip:\n(5⁰ - 3) + 438978 = x * x * x;   kiek x?')
                                    for i in range(9999999):
                                        mokat = input(':')
                                        if mokat == '76':
                                            print(f'teisingai')
                                            print(f'gerai o kaip:\nexp(3 sum_(n=0)^∞ (-1)^n × sin^(-1)(log(2))^(2 n + 1)/((2 n + 1)!) + log(2.625)) = _')
                                            for i in range(9999999):
                                                mokat = input(':')
                                                if mokat == '21':
                                                    print(f'teisingai')
                                                    print(f'mokytoja visai gerai mokate matematika be skaiciatuvo ir nenanudodama interneto')
                                                    print(f'iki')
                                                    break
                                                else:
                                                    print(f'neteisingai')
                                        else:
                                            print(f'neteisingai')
                                        break
                                else:
                                    print(f'mokytoja kaip jus nezinot jog 1 + 1 = 2 ar jus nesimoket matematikos ar kas?')
                                    mokat = input(':')
                                    if mokat == '':
                                        print(f'iki')
                                        break
                                    else:
                                        print(f'tai buvo retorinis klausimas')
                                        print(f'iki')
                                        break
                elif mokat == '1':
                    print(f'mokytoja ar galite tada dėl šito darbo pakelti iki 10?')
                    mokat = input(':')
                    if mokat == 'TAIP':
                        print(f'ačiū mokytoja už dešimtuka!')
                        break
                    else:
                        print(f'o iki 9?')
                        mokat = input(':')
                        if mokat == 'TAIP':
                            print(f'nu ir devynetukas gerai')
                            break
                        else:
                            print(f'o iki 8?')
                            mokat = input(':')
                            if mokat == 'TAIP':
                                print(f'aštuntukas... gerai')
                                break
                            else:
                                print(f'mokytoja jus man nebe patinkat')
                break