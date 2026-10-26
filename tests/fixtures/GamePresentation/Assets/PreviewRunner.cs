namespace PresentationLab
{
    public sealed class PreviewRunner
    {
        // The caller passes the same facts object used by the active lab flow.
        public void Run(PresentationFacts facts, CueChannels cues)
        {
            cues.Request("preview:begin");
            facts.ConfirmHit();
            facts.BeginUnlock();
            facts.CompleteUnlock();
            facts.ConfirmReward();
            cues.Request("preview:end");
        }
    }
}
