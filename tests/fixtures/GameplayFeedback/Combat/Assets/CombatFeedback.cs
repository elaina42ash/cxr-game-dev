using UnityEngine;
public sealed class CombatFeedback : MonoBehaviour
{
    private const float FeedbackDuration = 0.12f;
    private CombatLogic logic;
    private ICombatFeedbackChannels channels;
    public HitResult LastResult { get; private set; }
    public float LastPulseSeconds { get; private set; }
    public void Bind(CombatLogic next, ICombatFeedbackChannels nextChannels)
    {
        Unbind();
        logic = next;
        channels = nextChannels;
        logic.HitResolved += HandleResolved;
        logic.HitResolved += HandleConfirmedDamage;
    }
    public void NotifyAttackStarted() { channels?.PlayOneShot("Swing"); }
    private void HandleResolved(HitResult result)
    {
        LastResult = result;
        LastPulseSeconds = FeedbackDuration;
        channels?.PlayOneShot("Impact");
    }
    private void HandleConfirmedDamage(HitResult result)
    {
        if (result == HitResult.Damaged) channels?.PlayOneShot("Impact");
    }
    private void Unbind()
    {
        if (logic == null) return;
        logic.HitResolved -= HandleResolved;
        logic.HitResolved -= HandleConfirmedDamage;
        logic = null;
    }
    private void OnDisable() { Unbind(); }
}
