#Import required modules 
import socket
import threading 

HOST = '127.0.0.1'
PORT = 1234  #can use any port between 0 to 65535
LISTENER_LIMIT = 5
active_clients = [] #list of all currently connetected users

#function to listen for upcoming messages from a client
def listen_for_messages(client, username):

    while 1:

        message = client.recv(2048).decode('utf-8')
        if message != '':
           
           final_msg = username + '~ ' + message
           send_messages_to_all(final_msg)
        else:
            print(f"The message send  from client {username}is empty")

#function to send message to a single client
def send_message_to_client(client,message): 

    client.sendall(message.encode())


#function to send any new message to all the clients that
#are currently connected to the server
def send_messages_to_all(message):
    
    for user in active_clients:

        send_message_to_client(user [1],message)
   

#function to handle client 
def client_handler(client):
  
    
    #server will listen for client message that will
    #contain yhe username
    while 1:

        username = client.recv(2048).decode('utf-8')
        if username != '':
            active_clients.append((username, client))
            prompt_message = "server~ " + f"{username} has joined the chat"
            send_messages_to_all(prompt_message)
            break
        else:
            
            print("client Username is empty")

    threading.Thread(target=listen_for_messages, args=(client,username, )).start()     

#main function
def main():

    #creating the socket.class.object
    #AF_INET: we are going to use ipv4 addresses
    #sock_stream we are usi g tcp packets for communication 
    server = socket.socket(socket.AF_INET , socket.SOCK_STREAM)

    #creating a try catch block
    
    try:
        #provide the server with an address in the form of
        #host ip and port
        server.bind((HOST,PORT))
        print(f"Running the server on {HOST} {PORT}")
    except:
        print (f"unable to bind to host {HOST} and port {PORT}")

    #set server limit
    server.listen(LISTENER_LIMIT)

    #This while loop will keep listening to client connection
    while 1:
          
        client, address = server.accept()
        print(f"Successfully connected to client {address[0]}{address[1]}")

        threading.Thread(target=client_handler, args=(client, )).start()
 

if __name__=='__main__' :   
 main()
