using UnityEngine;

namespace EditorUIFixture
{
    // 静态演示数据；字段标识和持久内容均需保留。
    public sealed class ItemDefinition : ScriptableObject
    {
        public string itemId;
        public string displayName;
        [TextArea] public string description;
        public int maxStack = 1;
        public Sprite icon;
        public string debugNote;
    }
}
