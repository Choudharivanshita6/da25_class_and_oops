class Animal:

    name_of_animal = 'start'
    animal_sound = 'start'
    


    def __init__(self,nameOfAnomal,Animalsound):
      
      
      self.name_of_animal = nameOfAnomal            
      self.animal_sound = Animalsound

      print('inside class animal name = ',self.name_of_animal)
      print('inside class animal sound = ',self.sound)
            



        

 #invoke 
#an1 and an2 are instanace class #
an1 = Animal('dog')

print('outside of class animal_sound ', an1.animal_sound)
print('outside of class name_of_animal ', an1.name_of_animal)


print('')
print('')
print('')
print('')
print('')


an2 = Animal('cat','meow')