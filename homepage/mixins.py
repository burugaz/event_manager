class DataMixin:
    title_page = "Event Manager"
    paginate_by = 3
    extra_context = None

    def get_mixin_context(self, context):
        context.setdefault("title", self.title_page)
        return context

    def get_context_data(self, **kwargs):
        # ContextMixin добавляет extra_context в цепочке super().
        return self.get_mixin_context(super().get_context_data(**kwargs))
