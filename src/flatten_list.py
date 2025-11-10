def flatten_list(lst: list) -> list:
            out = []
            for item in lst:
                if isinstance(item, list):
                    out.extend(item)
                else:
                    out.append(item)
            return out


