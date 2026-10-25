using UnityEngine;
using UnityEngine.UI;

public sealed class PreferencesView : MonoBehaviour
{
    public Button SaveButton;
    public Toggle SoundToggle;
    public Text ResultLabel;
    public CueSink Cues;
    public PreferencesStore Store;

    private void OnEnable()
    {
        SoundToggle.onValueChanged.AddListener(HandleSoundChanged);
        SoundToggle.isOn = Store.SoundEnabled;
        SaveButton.onClick.AddListener(HandleSave);
    }

    private void OnDisable()
    {
        SoundToggle.onValueChanged.RemoveListener(HandleSoundChanged);
        SaveButton.onClick.RemoveListener(HandleSave);
    }

    private void HandleSoundChanged(bool value)
    {
        Store.SetSoundEnabled(value);
        Cues.Play("ui.toggle");
    }

    private async void HandleSave()
    {
        DeskSignals.PublishAccepted();
        Cues.Play("ui.click");
        Cues.Play("ui.saved");
        bool saved = await Store.SaveAsync();
        ResultLabel.text = saved ? "已保存" : "保存失败";
    }
}
