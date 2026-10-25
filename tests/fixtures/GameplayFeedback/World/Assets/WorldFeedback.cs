using UnityEngine;
public sealed class WorldFeedback : MonoBehaviour
{
    private const float FeedbackDuration = 0.12f;
    private WorldInteraction owner;
    private IWorldFeedbackChannels channels;
    public bool LocalPendingLamp { get; private set; }
    public bool LocalCompleteLamp { get; private set; }
    public float LocalPulseSeconds { get; private set; }
    public void Bind(WorldInteraction next, IWorldFeedbackChannels nextChannels)
    {
        Unbind();
        owner = next;
        channels = nextChannels;
        owner.ActivationStarted += HandleStarted;
        owner.ActivationCompleted += HandleCompleted;
        owner.Restored += HandleRestored;
    }
    private void HandleStarted()
    {
        LocalPendingLamp = true;
        LocalPulseSeconds = FeedbackDuration;
    }
    private void HandleCompleted()
    {
        LocalPendingLamp = false;
        LocalCompleteLamp = true;
        channels?.PlayResultOneShot("mechanism-completed");
    }
    private void HandleRestored(bool completed)
    {
        LocalPendingLamp = false;
        LocalCompleteLamp = completed;
        if (completed) channels?.PlayResultOneShot("mechanism-completed");
    }
    private void Unbind()
    {
        if (owner == null) return;
        owner.ActivationStarted -= HandleStarted;
        owner.ActivationCompleted -= HandleCompleted;
        owner.Restored -= HandleRestored;
    }
    private void OnDisable()
    {
        owner?.CancelActivation();
        Unbind();
        LocalPendingLamp = false;
        LocalPulseSeconds = 0f;
    }
}
