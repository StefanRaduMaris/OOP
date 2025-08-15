
from collections import deque

queue_list = deque()
device_list = deque()


def add_document(device, document_name):
    queue_list.append(device)
    device_list.append(document_name)
    #print(queue_list,device_list)

def print_document(queue,device):
    print(queue,device)
    
    while len(queue) != 0:
        queue_left=queue.popleft()
        
        device_left=device.popleft()
        
        print(f'Numele documentului {queue_left},dispozitivul pe care se printeaza e {device_left}') 

add_document('739','Pestele de balta dulce')
add_document('992','Cainele portocaliu')
add_document('662','California')

print_document(queue_list,device_list)