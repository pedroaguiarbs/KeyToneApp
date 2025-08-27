import librosa
import IPython.display as ipd
from tonal_fragment import Tonal_Fragment

# Carrega o arquivo de áudio
audio_path = 'linger.mpeg'
y, sr = librosa.load(audio_path)
y_harmonic, y_percussive = librosa.effects.hpss(y)

# Reproduz o áudio (opcional)
ipd.Audio(audio_path)

# Cria uma instância de Tonal_Fragment com o áudio harmônico
fragment = Tonal_Fragment(y_harmonic, sr)

# Use os métodos da classe para análise
fragment.print_key()
fragment.chromagram()
