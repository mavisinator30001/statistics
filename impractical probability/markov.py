import random as rn
from_alph_case = ['N', 'L', 'I', 'E', 'R', 'E', 'T', 'G', 'N', 'I', 'R', 'N', 'D', 'E', 'T', 'O', 'Y', 'E', 'X', 'M', 'E', 'O', 'D', 'H', 'O', 'E', 'R', 'Y', 'A', 'I', 'A', 'T', 'T', 'N', 'H', 'D', 'R', 'A', 'S', 'N', 'E', 'E', 'T', 'K', 'T', 'E', 'L', 'S', 'H', 'S', 'F', 'I', 'E', 'A', 'L', 'I', 'A', 'R', 'S', 'G', 'A', 'I', 'M', 'S', 'O', 'A', 'I', 'I', 'R', 'M', 'E', 'S', 'R', 'O', 'C', 'F', 'O', 'O', 'I', 'K', 'H', 'N', 'L', 'K', 'T', 'T', 'A', 'N', 'F', 'M', 'L', 'V', 'E', 'W', 'L', 'H', 'S', 'T', 'R', 'T', 'G', 'A', 'N', 'C', 'S', 'S', 'O', 'E', 'A', 'T', 'M', 'R', 'H', 'S', 'N', 'T', 'I', 'E', 'R', 'L', 'I', 'I', 'R', 'R', 'I', 'T', 'T', 'W', 'N', 'N', 'V', 'A', 'O', 'E', 'F', 'E', 'I', 'N', 'R', 'M', 'A', 'A', 'M', 'S', 'A', 'T', 'M', 'H', 'E', 'B', 'H', 'U', 'H', 'T', 'L', 'T', 'R', 'L', 'E', 'M', 'O', 'W', 'D', 'A', 'H', 'O', 'N', 'I', 'O', 'H', 'N', 'W', 'O', 'W', 'R', 'E', 'A', 'T', 'E', 'R', 'H', 'S', 'R', 'O', 'O', 'F', 'O', 'F', 'B', 'H', 'N', 'E', 'E', 'E', 'O', 'L', 'G', 'L', 'G', 'M', 'U', 'L', 'E', 'I', 'A', 'T', 'E', 'I', 'N', 'H', 'R', 'O', 'P', 'D', 'E', 'C', 'N', 'D', 'A', 'S', 'E', 'A', 'E', 'L', 'W', 'O', 'S', 'L', 'E', 'G', 'O', 'C', 'O', 'O', 'T', 'S', 'M', 'S', 'T', 'B', 'I', 'M', 'I', 'E', 'H', 'O', 'T', 'H', 'I', 'E', 'P', 'N', 'L', 'O', 'O', 'V', 'Y', 'M', 'S', 'E', 'I', 'N', 'R', 'O', 'T', 'Y', 'F', 'G', 'L', 'T', 'W', 'V', 'O', 'N', 'D', 'T', 'R', 'R', 'T', 'E', 'U', 'N', 'R', 'N', 'A', 'I', 'L', 'D', 'D', 'N', 'D', 'O', 'E', 'G', 'N', 'A', 'C', 'S', 'I', 'T', 'H', 'M', 'U', 'E', 'U', 'T', 'O', 'T', 'E', 'T', 'H', 'E', 'U', 'H', 'Y', 'O', 'E', 'I', 'L', 'N', 'E', 'E', 'T', 'O', 'O', 'N', 'T', 'B', 'S', 'R', 'N', 'I', 'O', 'O', 'O', 'N', 'G', 'S', 'O', 'T', 'E', 'D', 'H', 'E', 'I', 'G', 'H', 'Y', 'E', 'E', 'T', 'S', 'I', 'L', 'M', 'H', 'K', 'E', 'N', 'A', 'R', 'T', 'O', 'S', 'G', 'I', 'I', 'I', 'O', 'T', 'W', 'E', 'D', 'I', 'L', 'S', 'D', 'T', 'E', 'S', 'D', 'D', 'O', 'S', 'E', 'U', 'I', 'W', 'E', 'O', 'I', 'I', 'E', 'M', 'I', 'C', 'A', 'E', 'C', 'R', 'D', 'N', 'I', 'H', 'E', 'H', 'O', 'E', 'A', 'N', 'V', 'I', 'N', 'E', 'A', 'L', 'E', 'E', 'R', 'R', 'W', 'C', 'M', 'H', 'N', 'A', 'H', 'C', 'I', 'A', 'T', 'N', 'H', 'O', 'I', 'H', 'E', 'T', 'O', 'Y', 'I', 'B', 'T', 'U', 'A', 'A', 'W', 'L', 'U', 'M', 'A', 'A', 'T', 'R', 'Y', 'G', 'O', 'M', 'I', 'I', 'W', 'T', 'V', 'D', 'H', 'E', 'E', 'C', 'N', 'I', 'A', 'M', 'Y', 'N', 'C', 'M', 'A', 'I', 'N', 'E', 'H', 'L', 'I', 'A', 'V', 'I', 'O', 'H', 'E', 'I', 'H', 'L', 'T', 'S', 'E', 'E', 'D', 'M', 'A', 'M', 'E', 'N', 'T', 'R', 'G', 'D', 'H', 'A', 'S', 'H', 'H', 'T', 'A', 'C', 'O', 'N', 'H', 'E', 'T', 'O', 'F', 'S', 'E', 'G', 'T', 'W', 'C', 'A', 'T', 'D', 'L', 'F', 'X', 'R', 'E', 'C', 'N', 'O', 'S', 'N', 'N', 'V', 'B', 'H', 'O', 'S', 'E', 'H', 'O', 'E', 'N', 'O', 'H', 'N', 'R', 'L', 'A', 'T', 'E', 'V', 'T', 'E', 'N', 'R', 'P', 'E', 'F', 'Y', 'A', 'O', 'A', 'Y', 'O', 'M', 'C', 'G', 'T', 'T', 'E', 'T', 'E', 'W', 'Y', 'P', 'U', 'G', 'D', 'I', 'L', 'B', 'D', 'B', 'N', 'L', 'R', 'I', 'M', 'V', 'D', 'E', 'L', 'W', 'G', 'N', 'O', 'O', 'E', 'R', 'E', 'S', 'H', 'F', 'O', 'R', 'I', 'T', 'C', 'T', 'B', 'C', 'A', 'W', 'R', 'F', 'O', 'P', 'A', 'I', 'T', 'F', 'G', 'D', 'N', 'O', 'M', 'S', 'T', 'H', 'E', 'S', 'T', 'M', 'R', 'O', 'T', 'E', 'O', 'N', 'E', 'E', 'O', 'C', 'N', 'C', 'U', 'T', 'F', 'B', 'F', 'H', 'I', 'S', 'A', 'N', 'I', 'R', 'A', 'O', 'O', 'E', 'I', 'T', 'W', 'Y', 'S', 'Z', 'H', 'R', 'D', 'N', 'E', 'N', 'U', 'A', 'T', 'E', 'M', 'U', 'Y', 'W', 'S', 'T', 'V', 'D', 'A', 'O', 'G', 'O', 'N', 'T', 'K', 'K', 'B', 'R', 'W', 'S', 'W', 'R', 'E', 'D', 'A', 'D', 'N', 'O', 'E', 'T', 'U', 'L', 'P', 'M', 'P', 'G', 'O', 'W', 'G', 'Y', 'H', 'E', 'N', 'S', 'L', 'N', 'S', 'E', 'I', 'O', 'E', 'C', 'H', 'L', 'I', 'Y', 'F', 'B', 'I', 'T', 'E', 'O', 'T', 'S', 'H', 'J', 'N', 'E', 'Y', 'T', 'O', 'E', 'T', 'R', 'C', 'S', 'T', 'W', 'H', 'S', 'E', 'I', 'I', 'E', 'I', 'R', 'N', 'W', 'W', 'D', 'Y', 'C', 'H', 'F', 'S', 'A', 'C', 'T', 'E', 'O', 'I', 'R', 'R', 'H', 'O', 'C', 'I', 'E', 'O', 'N', 'T', 'A', 'G', 'R', 'I', 'I', 'D', 'K', 'D', 'Y', 'I', 'U', 'E', 'E', 'W', 'I', 'Y', 'T', 'E', 'U', 'A', 'H', 'P', 'M', 'E', 'M', 'Y', 'T', 'S', 'T', 'E', 'O', 'A', 'R', 'N', 'F', 'E', 'D', 'A', 'A', 'M', 'R', 'C', 'O', 'T', 'S', 'D', 'T', 'E', 'E', 'G', 'H', 'T', 'A', 'D', 'S']
print(len(from_alph_case))
iteration_counter = 20000000
return_array = []
identification_number = '0'


while int(identification_number) != 49:
    
    if len(return_array) == len(from_alph_case):
            identification_number = str(int(identification_number) + 1)
            return_array = []
    
    while len(return_array) != len(from_alph_case):
        
        

        random_number = rn.randint(0, len(from_alph_case)-1)
        
        return_array = return_array + [from_alph_case[random_number]]

    if str(return_array) == 'IHAVEWALKEDTHROUGHMANYLIVESSOMEOFTHEMMYOWNANDIAMNOTWHOIWASTHOUGHSOMEPRINCIPLEOFBEINGABIDESFROMWHICHISTRUGGLENOTTOSTRAYWHENILOOKBEHINDASIAMCOMPELLEDTOLOOKBEFOREICANGATHERSTRENGTHTOPROCEEDONMYJOURNEYISEETHEMILESTONESDWINDLINGTOWARDTHEHORIZONANDTHESLOWFIRESTRAILINGFROMTHEABANDONEDCAMPSITESOVERWHICHSCAVENGERANGELSWHEELONHEAVYWINGSOHIHAVEMADEMYSELFATRIBEOUTOFMYTRUEAFFECTIONSANDMYTRIBEISSCATTEREDHOWSHALLTHEHEARTBERECONCILEDTOITSFEASTOFLOSSESINARISINGWINDTHEMANICDUSTOFMYFRIENDSTHOSEWHOFELLALONGTHEWAYBITTERLYSTINGSMYFACEYETITURNITURNEXULTINGSOMEWHATWITHMYWILLINTACTTOGOWHEREVERINEEDTOGOANDEVERYSTONEONTHEROADPRECIOUSTOMEINMYDARKESTNIGHTWHENTHEMOONWASCOVEREDANDIROAMEDTHROUGHWRECKAGEANIMBUSCLOUDEDVOICEDIRECTEDMELIVEINTHELAYERSNOTONTHELITTERTHOUGHILACKTHEARTTODECIPHERITNODOUBTTHENEXTCHAPTERINMYBOOKOFTRANSFORMATIONSISALREADYWRITTENIAMNOTDONEWITHMYCHANGES':

        write_file_name = f'poemreturn{identification_number}.txt'
        open(write_file_name, 'w').write(''.join(return_array))
            
        if int(identification_number) >= 49:
            exit
    else:
        return_array = []
        iteration_counter += 1
    print(iteration_counter)
        
print(iteration_counter)
