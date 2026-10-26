namespace PresentationLab
{
    public sealed class EntrancePresentation
    {
        private readonly CueChannels cues;
        private string previousOwner;
        public bool TitleVisible { get; private set; }

        public EntrancePresentation(CueChannels cues) => this.cues = cues;

        public void Begin()
        {
            previousOwner = cues.CameraOwner;
            cues.TakeCamera("entrance");
            TitleVisible = true;
            cues.Request("entrance-motion");
        }

        public void Stop()
        {
            TitleVisible = false;
            cues.TakeCamera(previousOwner);
        }
    }
}
