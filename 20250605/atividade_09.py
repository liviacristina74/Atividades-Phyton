normal=0
febril=0
febre=0
febre_alta=0
soma_normal=0
soma_febril=0
soma_febre=0
soma_febre_alta=0
total_temperaturas=0
total_pessoas=0
while True:
        temp = float(input(f"digite uma temperatura (ou digite -1 para sair)"))
        if temp == -1 :
                print("obrigada")
                break
        total_temperaturas = total_temperaturas+temp
        total_pessoas = total_pessoas + 1
        if temp <= 37.2:
            normal += 1
            soma_normal +=temp
            print ("temperatura normal")
        elif  37.2 > temp <= 38.0:
               febril+= 1
               soma_febril +=temp
               print("estado febril")
        elif 38.1 > temp <=39.0:
               febre+= 1
               soma_febre += temp
               print("febre")
        elif 39.0 >temp <=39.0:
               febre+= 1
               soma_febre_alta += temp
               print("febre alta")
if total_temperaturas >0:
        media__geral = total_temperaturas/total_pessoas
        media_normal = soma_normal/normal if normal > 0 else 0
        media_febril = soma_febril/febril if febril > 0 else 0
        media_febre = soma_febre/febre if febre > 0 else 0
        media_febre_alta = soma_febre_alta/ febre_alta  if febre_alta > 0 else 0
print(f"normal:{normal}pessoas-media:{media_normal:.2f}ºc")   
print(f"estado febril:{febril}pessoas-media:{media_normal:.2f}ºc")
print(f"febre:{febre}pessoas-media:{media_normal:.2f}ºc")
print(f"febre alta:{febre_alta}pessoas-media:{media_normal:.2f}ºc")
print(f"media_geral:{media__geral}pessoas-media:{media__geral:.2f}")