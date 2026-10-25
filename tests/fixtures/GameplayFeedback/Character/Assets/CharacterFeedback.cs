using UnityEngine;
public sealed class CharacterFeedback : MonoBehaviour
{
    private const float FeedbackDuration = 0.12f;
    [SerializeField] private TrailRenderer trailVisual;
    private CharacterMotion motion;
    private ICharacterFeedbackChannels channels;
    public bool LocalTrailActive { get; private set; }
    public float BlinkRemainingSeconds { get; private set; }
    public void Bind(CharacterMotion next, ICharacterFeedbackChannels nextChannels)
    {
        Unbind();
        motion = next;
        channels = nextChannels;
        motion.DashAccepted += HandleStarted;
        motion.DashEnded += HandleEnded;
    }
    private void HandleStarted()
    {
        LocalTrailActive = true;
        BlinkRemainingSeconds = FeedbackDuration;
        if (trailVisual != null) trailVisual.emitting = true;
        channels?.PlayOneShot("dash-start");
    }
    private void HandleEnded()
    {
        channels?.PlayOneShot("dash-end");
    }
    public void Tick(float delta)
    {
        BlinkRemainingSeconds = Mathf.Max(0f, BlinkRemainingSeconds - delta);
    }
    private void Unbind()
    {
        if (motion == null) return;
        motion.DashAccepted -= HandleStarted;
        motion.DashEnded -= HandleEnded;
        motion = null;
    }
    private void OnDisable() { Unbind(); }
}
