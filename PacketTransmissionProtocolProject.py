class Packet:
    def __init__(self, source_address, destination_address, sequence_number, is_ack=False, data=None):
            self.__source_address = source_address
            self.__destination_address = destination_address
            self.__sequence_number = sequence_number
            self.__is_ack = is_ack
            self.__data = data
            # Packet constructor
    pass

    def __repr__(self):
        return (f"Packet(Source IP: {self.__source_address}, Dest IP: "
                f"{self.__destination_address}, #Seq: {self.__sequence_number}, Is ACK: {self.__is_ack}, Data: {self.__data})")
    # Returns packet information
    pass
         # From line 17 - 39 setters/getters
    def get_source_address(self):
        return self.__source_address
    pass

    def get_destination_address(self):
        return self.__destination_address
    pass

    def get_sequence_number(self):
        return self.__sequence_number
    pass

    def set_sequence_number(self, seq_num):
        self.__sequence_number = seq_num
    pass

    def get_is_ack(self):
        return self.__is_ack
    pass

    def get_data(self):
        return self.__data
    pass


class Communicator:
    def __init__(self, address):
            self.__address = address
            self.__current_sequence_number = None
    pass
    # From line 48 - 58 setters/getters
    def get_address(self):
        return self.__address
    pass

    def get_current_sequence_number(self):
        return self.__current_sequence_number
    pass

    def set_current_sequence_number(self, seq_num):
        self.__current_sequence_number = seq_num
    pass

    def send_packet(self, packet):
        seq_num = packet.get_sequence_number()
        # Print a msg that the packet was sent
        print(f"Sender: Packet Seq Num: {seq_num} was sent")
        return packet
        pass

    def increment_current_seq_num(self):
        # Check if the current sequence number is not None
        if self.__current_sequence_number is not None:
            # Increment the current sequence number
            self.__current_sequence_number += 1
        pass

class Sender(Communicator):
    def __init__(self, address, num_letters_in_packet):
        Communicator.__init__(self, address)
        self.__packet_in_letters_num = num_letters_in_packet
        pass

    def prepare_packets(self, message, destination_address):
        if not message:
            # In case of an empty string sends this msg
            print("Not sending an empty string!")
            return []
        if not any(c.isalnum() or c.isspace() for c in message):
            # In case of a special characters only without space sends the following msg
            print("Message contains only special characters.")
            return []
        packets = []
        # Divide the message into packets of num_letters_in_packet length
        for i in range(0, len(message), self.__packet_in_letters_num):
            packet_data = message[i:i + self.__packet_in_letters_num]
            # Add spaces to make the packet_data length equal to num_letters_in_packet
            packet_data += ' ' * (self.__packet_in_letters_num - len(packet_data))
            # Create Packet objects and append them to packets list
            packet = Packet(self.get_address(), destination_address, i // self.__packet_in_letters_num,
                            data=packet_data)
            packets.append(packet)
        return packets

        pass

    def receive_ack(self, acknowledgment_packet):
        # Get the acknowledgment status from the acknowledgment packet
        return acknowledgment_packet.get_is_ack()
        pass

class Receiver(Communicator):
    def __init__(self, address):
        # Initialize the Communicator superclass with the given address
        super().__init__(address)
        # Initialize an empty list to store received packets
        self.__packets_received = []
        pass

    def receive_packet(self, packet):
        # Save the received packet
        self.__packets_received.append(packet)
        # Create acknowledgment packet
        acknowledgment_packet = Packet(packet.get_destination_address(), packet.get_source_address(),
                                       packet.get_sequence_number(), is_ack=True)
        print(f"Receiver: Received packet sequence number: {packet.get_sequence_number()}")
        return acknowledgment_packet
        pass

    def get_message_by_received_packets(self):
        # Combine the data from all received packets into one message
        message = ''.join(packet.get_data().strip() for packet in self.__packets_received)
        return message
        pass

if __name__ == '__main__':
    source_address = "192.168.1.1"
    destination_address = "192.168.2.2"
    message = "What is up?"
    num_letters_in_packet = 3

    sender = Sender(source_address, num_letters_in_packet)
    receiver = Receiver(destination_address)

    packets = sender.prepare_packets(message, receiver.get_address())

    # setting current packet
    if packets:
        start_interval_index = packets[0].get_sequence_number()
    else:
        # Handle the case where packets list is empty
        start_interval_index = None
        exit()

    # setting current packet in the sender and receiver
    sender.set_current_sequence_number(start_interval_index)
    receiver.set_current_sequence_number(start_interval_index)

    # setting the last packet
    last_packet_sequence_num = packets[-1].get_sequence_number()
    receiver_current_packet = receiver.get_current_sequence_number()

    while receiver_current_packet <= last_packet_sequence_num:
        current_index = sender.get_current_sequence_number()
        packet = packets[current_index]
        packet = sender.send_packet(packet)

        ack = receiver.receive_packet(packet)

        result = sender.receive_ack(ack)

        if result == True:

            sender.increment_current_seq_num()
            receiver.increment_current_seq_num()

        receiver_current_packet = receiver.get_current_sequence_number()

    full_message = receiver.get_message_by_received_packets()
    print(f"Receiver message: {full_message}")
