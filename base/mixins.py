class UserFilteredQuerysetMixin:
    ''' to filter data based on user '''
    filterd_lst = []

    def __init__(self, user=None, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

        if user and hasattr(self, 'user_filtered_fields'):
            for field_name, user_field in self.user_filtered_fields.items():
                if field_name in self.fields:
                    model = self.fields[field_name].queryset.model
                    filter_kwargs = {user_field: user}
                    self.fields[field_name].queryset = model.objects.filter(**filter_kwargs)