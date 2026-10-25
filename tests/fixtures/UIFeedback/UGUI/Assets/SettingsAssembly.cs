using UnityEngine;

public sealed class SettingsAssembly : MonoBehaviour
{
    public PreferencesView View;
    public ButtonMotion Motion;
    public SharedClickAudio SharedAudio;
    public CueSink ProjectCues;

    private void Awake()
    {
        Motion.Target = (RectTransform)View.SaveButton.transform;
        SharedAudio.Cues = ProjectCues;
        View.Cues = ProjectCues;
    }
}
