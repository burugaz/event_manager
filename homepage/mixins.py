class DataMixin:
    title = "Event Manager"
    paginate_by = 3

    def get_context_data(self, **kwargs):
        return super().get_context_data(title=self.title, **kwargs)
