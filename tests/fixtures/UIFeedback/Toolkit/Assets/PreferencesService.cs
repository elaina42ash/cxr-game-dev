using System.Threading.Tasks;
using UnityEngine;

public abstract class PreferencesService : MonoBehaviour
{
    public abstract bool SoundEnabled { get; }
    public abstract void SetSoundEnabled(bool value);
    public abstract Task<bool> SaveAsync();
    public abstract void PlayCue(string semanticKey);
}
