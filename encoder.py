import wave

# This script will take a text message and hide it in a .wav file
def hide_message(audio_path, message, output_path):
    audio = wave.open(audio_path, mode='rb')
    frame_bytes = bytearray(list(audio.readframes(audio.getnframes())))

    # Convert message to bits
    message += "###" # Delimiter to know when the message ends
    bits = ''.join(format(ord(i), '08b') for i in message)

    # Modify the LSB of the audio bytes
    for i, bit in enumerate(bits):
        frame_bytes[i] = (frame_bytes[i] & 254) | int(bit)

    # Save the new "hidden" audio file
    with wave.open(output_path, 'wb') as fd:
        fd.setparams(audio.getparams())
        fd.writeframes(frame_bytes)
    print(f"Message hidden in {output_path}")

hide_message('song.wav', 'TopSecretMessage', 'encrypted_song.wav')
