from .card import card, section, container
from .sheet import sheet
## from .rate import rate, 通过懒加载加载
from .button import button, button_group, button_toggle
## from .link import link, 通过懒加载加载
## from .icon import icon, icon_with_bg
## from .space import space
## from .splitter import splitter, 通过懒加载加载
## from .tag import tag, 通过懒加载加载
## from .text import text, 通过懒加载加载
## from .checkbox import checkbox, checkboxes 通过懒加载加载
## from .autocomplete import autocomplete, 通过懒加载加载
## from .input import input, text_input 通过懒加载加载
## from .input_number import input_number
## from .radio import radio 通过懒加载加载
## from .selectbox import selectbox
## from .slider import slider
## from .switch import switch, 通过懒加载加载
## from .upload import upload, 通过懒加载加载
## from .avatar import avatar, 通过懒加载加载
## from .badge import badge, 通过懒加载加载
## from .carousel import carousel, 通过懒加载加载
## from .collapse import collapse, 通过懒加载加载
## from .descriptions import descriptions, 通过懒加载加载
## from .empty import empty
## from .image import image
## from .table import table, 通过懒加载加载
## from .grid import grid, 通过懒加载加载
## from .columns import columns, 通过懒加载加载
## from .alert import alert, 通过懒加载加载
## from .dialog import dialog, 通过懒加载加载
## from .messagebox import messagebox
## from .tabs import tabs 通过懒加载加载
## from .affix import affix 通过懒加载加载
## from .breadcrumb import breadcrumb 通过懒加载加载
## from .anchor import anchor, 通过懒加载加载
## from .panel import panel, 通过懒加载加载
## from .divider import divider, 通过懒加载加载
## from .htmlview import htmlview, 通过懒加载加载
## from .menu import menu, 通过懒加载加载
## from .video import video, 通过懒加载加载
## from .audio import audio, 通过懒加载加载
## from .overlay import overlay, 通过懒加载加载
# Web Audio API 组件
from .web_audio import web_audio
from .markdown import markdown, md
from .write import write
## from .colorpicker import colorpicker, 通过懒加载加载
## from .popconfirm import popconfirm, 通过懒加载加载
from .layout import row, col, center ###, 通过懒加载加载
from .footer import footer
from .toolbar import toolbar
from .listbox import listbox
## from .timer import timer, 通过懒加载加载
## from .plot import plot, 通过懒加载加载
from ss_core.print import myprint

__all__ = [
    'card', 'section', 'container', 'sheet',
    'rate',
    'button', 'button_group', 'button_toggle',
    'link',
    'icon', 'icon_with_bg',
    'space', 'spacer',
    'splitter',
    'text',
    'checkbox', 'checkboxes',
    'autocomplete',
    'input', 'text_input', 'textarea',
    'radio',
    'selectbox',
    'slider',
    'pagination',
    'switch',
    'upload',
    'avatar',
    'badge',
    'carousel',
    'collapse',
    'descriptions',
    'empty',
    'image',
    'table',
    'table_v1',
    'grid',
    'columns',
    'panes',
    'alert',
    'dialog',
    'messagebox',
    'tabs',
    'affix',
    'breadcrumb',
    'anchor',
    'panel',
    'divider',
    'htmlview',
    'menu',
    'video',
    'audio',
	'wave_audio',
	'overlay',
    'markdown', 'md',
    'write',
    'colorpicker',
    'popconfirm',
    'row', 'col', 'center',
    'footer',
    'toolbar',
    'listbox',
    'timer',
    'plot',
    'echarts',
    'tag'
]

import importlib

class LazyLoader:
    """
    一个用于实现模块级懒加载的包装器类。
    """
    def __init__(self, module_name, attr_name=None):
        self.module_name = module_name
        self.attr_name = attr_name
        self._module = None
        self._target = None

    def _load(self):
        if self._module is None:
            # 这里才真正执行导入
            myprint("真得调入懒加载组件:", self.module_name, color = "red")
            self._module = importlib.import_module(self.module_name)
            
            # 如果指定了属性名，获取该属性
            if self.attr_name:
                self._target = getattr(self._module, self.attr_name)
        return self._module

    def __getattr__(self, name):
        # 当访问任何属性时（如 ss.text.style），先加载模块
        self._load()
        
        # 如果有目标属性，从目标属性获取
        if self._target:
            return getattr(self._target, name)
        # 否则从模块获取
        return getattr(self._module, name)

    # --- 新增的关键方法 ---
    def __call__(self, *args, **kwargs):
        # 当对象被像函数一样调用时（如 ss.text(...)），执行此方法
        # 1. 首先加载真实的模块
        self._load()
        
        # 2. 如果有目标属性，直接调用它
        if self._target:
            return self._target(*args, **kwargs)
        
        # 3. 否则，假设模块中有一个与模块同名的函数/类
        #    例如，从 '.text' 模块中获取 'text' 函数
        module = self._module
        target_name = module.__name__.split('.')[-1]
        target_func = getattr(module, target_name)
        
        # 4. 调用这个函数/类，并返回其结果
        return target_func(*args, **kwargs)

# 1. 将直接导入改为懒加载代理
# 例如，text 组件
# 注意：当同一个模块导出多个函数时，需要使用第二个参数(attr_name)指定要调用的函数名称
# 例如：checkboxes 和 checkbox 在同一个模块中，需要明确指定调用 checkboxes 函数

checkbox = LazyLoader('ss_ui.checkbox')
checkboxes = LazyLoader('ss_ui.checkbox', 'checkboxes')  # attr_name='checkboxes' 指定调用的函数
rate = LazyLoader('ss_ui.rate')
link = LazyLoader('ss_ui.link')
splitter = LazyLoader('ss_ui.splitter')
text = LazyLoader('ss_ui.text')
autocomplete = LazyLoader('ss_ui.autocomplete')
upload = LazyLoader('ss_ui.upload')
table = LazyLoader('ss_ui.table')
menu = LazyLoader('ss_ui.menu')
video = LazyLoader('ss_ui.video')
audio = LazyLoader('ss_ui.audio')
# 将 wave_audio 映射到 audio(show_wave=True)
def wave_audio(*args, **kwargs):
    # 确保 show_wave 为 True
    kwargs['show_wave'] = True
    from .audio import audio
    return audio(*args, **kwargs)
input = LazyLoader('ss_ui.input')
text_input = LazyLoader('ss_ui.input')
textarea = LazyLoader('ss_ui.input', 'textarea')
input_number = LazyLoader('ss_ui.input_number')
radio = LazyLoader('ss_ui.radio')
selectbox = LazyLoader('ss_ui.selectbox')
slider = LazyLoader('ss_ui.slider')
pagination = LazyLoader('ss_ui.pagination')
tabs = LazyLoader('ss_ui.tabs')
affix = LazyLoader('ss_ui.affix')
breadcrumb = LazyLoader('ss_ui.breadcrumb')
grid = LazyLoader('ss_ui.grid')
columns = LazyLoader('ss_ui.columns')
image = LazyLoader('ss_ui.image')
alert = LazyLoader('ss_ui.alert')
dialog = LazyLoader('ss_ui.dialog')
messagebox = LazyLoader('ss_ui.messagebox')
upload = LazyLoader('ss_ui.upload')
avatar = LazyLoader('ss_ui.avatar')
badge = LazyLoader('ss_ui.badge')
carousel = LazyLoader('ss_ui.carousel')
collapse = LazyLoader('ss_ui.collapse')
descriptions = LazyLoader('ss_ui.descriptions')
empty = LazyLoader('ss_ui.empty')
switch = LazyLoader('ss_ui.switch')
anchor = LazyLoader('ss_ui.anchor')
panel = LazyLoader('ss_ui.panel')
divider = LazyLoader('ss_ui.divider')
htmlview = LazyLoader('ss_ui.htmlview')
overlay = LazyLoader('ss_ui.overlay')
colorpicker = LazyLoader('ss_ui.colorpicker')
popconfirm = LazyLoader('ss_ui.popconfirm')
timer = LazyLoader('ss_ui.timer')
# 特殊处理 plot，因为 line 等方法是 Plot 类的实例方法
plot = LazyLoader('ss_ui.plot', 'plot')
echarts = LazyLoader('ss_ui.echarts', 'echarts')
space = LazyLoader('ss_ui.space')
spacer = LazyLoader('ss_ui.space', 'spacer')
table_v1 = LazyLoader('ss_ui.table_v1', 'table')

# 正确写法 - 需要分别懒加载每个函数
icon = LazyLoader('ss_ui.icon', 'icon')
icon_with_bg = LazyLoader('ss_ui.icon', 'icon_with_bg')
# 添加panes的懒加载
panes = LazyLoader('ss_ui.panes')
# 添加tag的懒加载
tag = LazyLoader('ss_ui.tag')