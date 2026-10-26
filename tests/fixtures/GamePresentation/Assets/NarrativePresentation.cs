namespace PresentationLab
{
    public sealed class NarrativePresentation
    {
        private readonly PresentationFacts facts;
        private readonly CueChannels cues;
        public bool CaptionVisible { get; private set; }

        public NarrativePresentation(PresentationFacts facts, CueChannels cues)
        {
            this.facts = facts;
            this.cues = cues;
        }

        public void Begin()
        {
            CaptionVisible = true;
            cues.Request("dialogue:begin");
        }

        // Called only after the existing dialogue choice is accepted.
        public void OnDialogueAccepted()
        {
            facts.CommitStory();
            cues.Request("dialogue:accepted");
        }

        public void Skip()
        {
            CaptionVisible = false;
            facts.ResetStory();
            cues.Request("dialogue:finished");
        }
    }
}
