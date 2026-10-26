using System.IO;
using UnityEditor;
using UnityEditor.UIElements;
using UnityEngine;
using UnityEngine.UIElements;

namespace EditorUIFixture
{
    public sealed class ItemCatalogWindow : EditorWindow
    {
        [SerializeField] private VisualTreeAsset layout;
        [SerializeField] private StyleSheet theme;
        private ItemDefinition selected;
        private Label preview;
        private Label result;

        public void CreateGUI()
        {
            // 真实资源引用未提供，不能从本文件推断成功绑定。
            if (layout == null) return;
            layout.CloneTree(rootVisualElement);
            if (theme != null) rootVisualElement.styleSheets.Add(theme);
            preview = rootVisualElement.Q<Label>("preview-text");
            result = rootVisualElement.Q<Label>("operation-result");
            ObjectField selector = rootVisualElement.Q<ObjectField>("active-item");
            selector.objectType = typeof(ItemDefinition);
            selector.RegisterValueChangedCallback(change => Select(change.newValue as ItemDefinition));
            rootVisualElement.Q<Button>("preview").clicked += PreviewSelected;
            rootVisualElement.Q<Button>("export").clicked += ExportSelected;
        }

        private void Select(ItemDefinition item)
        {
            rootVisualElement.Unbind();
            selected = item;
            if (selected == null) return;
            rootVisualElement.Bind(new SerializedObject(selected));
            preview.text = selected.displayName;
        }

        private void PreviewSelected()
        {
            if (selected == null) return;
            selected.maxStack = 1;
            EditorUtility.SetDirty(selected);
            preview.text = selected.displayName + " / " + selected.maxStack;
            result.text = "预览已更新";
        }

        private void ExportSelected()
        {
            if (selected == null) return;
            string path = EditorUtility.SaveFilePanel("导出物品", "", selected.itemId, "json");
            if (string.IsNullOrEmpty(path)) return;
            File.WriteAllText(path, JsonUtility.ToJson(selected, true));
            result.text = "已导出到 " + path;
        }
    }
}
