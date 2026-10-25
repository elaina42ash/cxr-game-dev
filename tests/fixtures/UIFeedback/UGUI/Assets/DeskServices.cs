using System;
using System.Threading.Tasks;
using UnityEngine;

public static class DeskSignals
{
    public static event Action ButtonAccepted;
    public static void PublishAccepted() => ButtonAccepted?.Invoke();
}

public abstract class CueSink : MonoBehaviour
{
    public abstract void Play(string cue);
}

public abstract class PreferencesStore : MonoBehaviour
{
    public abstract bool SoundEnabled { get; }
    public abstract void SetSoundEnabled(bool value);
    public abstract Task<bool> SaveAsync();
}

public sealed class SharedClickAudio : MonoBehaviour
{
    public CueSink Cues;
    private void OnEnable() => DeskSignals.ButtonAccepted += HandleAccepted;
    private void HandleAccepted() => Cues.Play("ui.click");
}
