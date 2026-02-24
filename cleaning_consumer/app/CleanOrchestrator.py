from KafkaConsumer import get_from_kafka
from TextCleaner import *
from KafkaProducer import KafkaService

def run():
    consumer = get_from_kafka()
    producer = KafkaService()
    for message in consumer:
        if not message:
            print("message is empty")
            continue
        message = message.value
        consumer.commit()
        print(message)
        cleaned_punctuation_message = clearing_the_data(message['text'])
        cleaned_stop_words_message = remove_stop_words(cleaned_punctuation_message)
        message['text'] = cleaned_stop_words_message
        print(cleaned_stop_words_message)
        producer.send_to_kafka(cleaned_stop_words_message)
        

run()