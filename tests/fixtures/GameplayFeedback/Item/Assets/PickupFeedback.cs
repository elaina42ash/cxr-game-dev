using UnityEngine;
public sealed class PickupFeedback : MonoBehaviour
{
    private const float FeedbackDuration = 0.12f;
    private PickupLogic logic;
    private IItemResultAudio resultAudio;
    public string LocalLabel { get; private set; }
    public float LocalFlashSeconds { get; private set; }
    public void Bind(PickupLogic next, IItemResultAudio nextAudio)
    {
        Unbind();
        logic = next;
        resultAudio = nextAudio;
        logic.PickupCompleted += HandleResult;
    }
    private void HandleResult(PickupResult result)
    {
        LocalLabel = result.ToString();
        LocalFlashSeconds = FeedbackDuration;
        if (result != PickupResult.Rejected)
            resultAudio?.PlayResultOneShot("pickup-success");
    }
    private void Unbind()
    {
        if (logic == null) return;
        logic.PickupCompleted -= HandleResult;
        logic = null;
    }
    private void OnDisable()
    {
        Unbind();
        LocalLabel = null;
        LocalFlashSeconds = 0f;
        resultAudio?.StopAllResultSounds();
    }
}
